import json, math, sqlite3, tempfile, threading, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from omapet.engine import act, advance
from omapet.model import Pet, normalize_pair_bonds
from omapet.store import Store

T0 = 1_700_000_000.0

def make_store(tmp):
    s = Store(Path(tmp) / "pet.sqlite3")
    s.transact(T0)
    return s

def pet_dict(**kw):
    p = Pet.create(T0, "Test", species="dog")
    d = p.to_dict(); d.update(kw); return d

class PetValidationTests(unittest.TestCase):
    def test_unknown_species_rejected_on_load(self):
        with self.assertRaises(ValueError): Pet(**pet_dict(species="dragon"))
    def test_unknown_stage_rejected(self):
        with self.assertRaises(ValueError): Pet(**pet_dict(stage="elder"))
    def test_non_finite_and_negative_stats_rejected(self):
        for kw in ({"hunger": math.nan}, {"energy": math.inf}, {"hunger": -1}, {"born_at": -5}, {"updated_at": math.inf}):
            with self.subTest(kw=kw), self.assertRaises(ValueError): Pet(**pet_dict(**kw))
    def test_non_finite_pair_bond_rejected(self):
        with self.assertRaises(ValueError): normalize_pair_bonds({"x": math.inf})
    def test_non_dict_calls_cooldowns_rejected(self):
        for kw in ({"calls": []}, {"cooldowns": []}, {"calls": {"hunger": "soon"}}):
            with self.subTest(kw=kw), self.assertRaises(ValueError): Pet(**pet_dict(**kw))
    def test_bad_settings_types_rejected(self):
        for kw in ({"notifications": "yes"}, {"mode": 3}, {"roaming": 1}):
            with self.subTest(kw=kw), self.assertRaises(ValueError): Pet(**pet_dict(settings={"notifications": True, "mode": "cozy", "roaming": False, "roam_family": False, **{k: v for k, v in kw.items()}}))
    def test_non_string_name_rejected(self):
        with self.assertRaises(ValueError): Pet.create(T0, 42)

class TransactValidationTests(unittest.TestCase):
    def test_non_finite_or_negative_now_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = Store(Path(tmp) / "p.sqlite3")
            for bad in (math.nan, math.inf, -1, "now", True):
                with self.subTest(bad=bad), self.assertRaises(ValueError): s.transact(bad)
    def test_malformed_pet_json_rejected_without_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            with s.connect() as db: db.execute("UPDATE pets SET state=?", ("{not json",))
            with self.assertRaises((ValueError, json.JSONDecodeError)): s.transact(T0 + 60)
            with s.connect() as db: self.assertEqual(db.execute("SELECT state FROM pets").fetchone()[0], "{not json")
    def test_malformed_egg_parents_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            with s.connect() as db:
                db.execute("UPDATE pets SET state=?", (json.dumps(pet_dict(house_id="cottage")),))
                db.execute("INSERT INTO eggs(id,species,bought_at,hatch_at,hatched_at,house_id,parents,harmony) VALUES(?,?,?,?,?,?,?,?)",
                           ("e1", "dog", T0, T0, T0, "cottage", '[{"name":"NoId"}]', 0.5))
            with self.assertRaises(ValueError): s.transact(T0 + 60, hatch_name="Hatched")
    def test_unknown_egg_species_rejected_on_claim(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            with s.connect() as db:
                db.execute("INSERT INTO eggs(id,species,bought_at,hatch_at,hatched_at,house_id,parents,harmony) VALUES(?,?,?,?,?,?,?,?)",
                           ("e1", "dragon", T0, T0, T0, "cottage", "[]", 0.5))
            with self.assertRaises(ValueError): s.transact(T0 + 60, claim_notice=True)
    def test_malformed_codex_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            with s.connect() as db: db.execute("UPDATE app_state SET value=? WHERE key='codex'", ("{bad",))
            with self.assertRaises(ValueError): s.transact(T0 + 60)
    def test_concurrent_transacts_do_not_corrupt(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp); errors = []
            def work():
                try: s.transact(T0 + 60)
                except Exception as e: errors.append(e)
            threads = [threading.Thread(target=work) for _ in range(4)]
            [t.start() for t in threads]; [t.join() for t in threads]
            # Serialized via BEGIN IMMEDIATE: no lost/corrupt rows; busy errors acceptable only if state valid
            with s.connect() as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM pets").fetchone()[0], 1)
                Pet(**json.loads(db.execute("SELECT state FROM pets").fetchone()[0]))

class EngineTests(unittest.TestCase):
    def test_walk_without_attention_is_visual_only(self):
        # Visual-only stroll: sets walk_until, no stats/cooldown side effects (existing behavior).
        p = Pet.create(T0, "W"); p.calls = {}
        before = (p.hunger, p.happiness, p.energy)
        _, msg = act(p, "walk", T0)
        self.assertIn("stroll", msg); self.assertEqual(p.walk_until, T0 + 300)
        self.assertNotIn("walk", p.cooldowns); self.assertEqual((p.hunger, p.happiness, p.energy), before)
    def test_act_rejects_non_finite_now(self):
        with self.assertRaises(ValueError): act(Pet.create(T0, "X"), "pet", math.nan)
    def test_advance_rejects_unknown_species_via_validation(self):
        p = Pet.create(T0, "Y"); p.species = "dragon"  # bypass post_init only in test setup
        # advance must not silently succeed with KeyError-free garbage; ValueError expected
        with self.assertRaises(ValueError): advance(p, T0 + 60)
    def test_clock_rollback_does_not_rewind(self):
        p = Pet.create(T0, "R"); p.hunger = 50
        advance(p, T0 - 100); self.assertEqual(p.updated_at, T0); self.assertEqual(p.hunger, 50)

class BackupTests(unittest.TestCase):
    def test_backup_missing_parent_and_existing_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            with self.assertRaises(ValueError): s.backup(Path(tmp) / "nope" / "b.sqlite3")
            dest = s.backup(Path(tmp) / "b.sqlite3"); self.assertTrue(dest.exists())
            with self.assertRaises(FileExistsError): s.backup(dest)
            # temp file cleaned up: only db + backup remain
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["b.sqlite3", "pet.sqlite3"])

    def test_backup_never_overwrites_concurrently_created_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = make_store(tmp)
            dest = Path(tmp) / "race.sqlite3"
            orig_connect = s.connect
            class RacingConnection:
                def __init__(self, cm): self._cm = cm; self._db = None
                def __enter__(self): self._db = self._cm.__enter__(); return self
                def __exit__(self, *a): return self._cm.__exit__(*a)
                def backup(self, target):
                    self._db.backup(target)
                    dest.write_bytes(b"preexisting-file")
            s.connect = lambda: RacingConnection(orig_connect())
            with self.assertRaises(FileExistsError):
                s.backup(dest)
            self.assertEqual(dest.read_bytes(), b"preexisting-file")
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["pet.sqlite3", "race.sqlite3"])

class ReleasePolishTests(unittest.TestCase):
    def test_toy_purchase_pools_household_buttons(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = Store(Path(tmp) / "pet.sqlite3")
            p1, *_ = s.transact(T0, start_pet=("dog", "Biscuit"))
            with s.connect() as db:
                row = json.loads(db.execute("SELECT state FROM pets WHERE id = ?", (p1.id,)).fetchone()[0])
                row["inventory"]["buttons"] = 14
                db.execute("UPDATE pets SET state = ? WHERE id = ?", (json.dumps(row), p1.id))
            s.transact(T0 + 10, adopt_species="cat")
            egg, *_ = s.transact(T0 + 3 * 3600, check_in=True)
            p2, *_ = s.transact(T0 + 3 * 3600 + 5, hatch_name="Mochi")
            self.assertEqual(p2.inventory["buttons"], 0)
            p2, _, msg, _, _, _, houses_state = s.transact(T0 + 3 * 3600 + 10, action="buy", item="yarn")
            self.assertIn("yarn", p2.inventory["items"])
            self.assertEqual(p2.inventory["selected"], "yarn")
            self.assertEqual(p2.inventory["buttons"], 0)
            self.assertEqual(houses_state["total_buttons"], 0)
            self.assertIn("brings home", msg)

    def test_notification_body_escapes_markup(self):
        from omapet.notifications import format_body
        self.assertEqual(format_body('<b>Biscuit</b> & <img src="x">'),
                         '&lt;b&gt;Biscuit&lt;/b&gt; &amp; &lt;img src="x"&gt;')

    def test_proactive_hangout_earns_daily_buttons_up_to_cap(self):
        p = Pet.create(T0, "Biscuit")
        p.calls = {}
        _, m1 = act(p, "play", T0)
        self.assertIn("button", m1)
        _, m2 = act(p, "treat", T0 + 120, "biscuit")
        self.assertIn("button", m2)
        _, m3 = act(p, "train", T0 + 240)
        self.assertIn("button", m3)
        self.assertEqual(p.inventory["buttons"], 3)
        # 4th action on the same local day respects DAILY_BUTTON_LIMIT (3)
        _, m4 = act(p, "play", T0 + 400)
        self.assertNotIn("button", m4)
        self.assertEqual(p.inventory["buttons"], 3)

if __name__ == "__main__": unittest.main()
