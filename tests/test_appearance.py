from collections import Counter
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from omapet.appearance import (
    BREED_COATS, BREED_PATTERNS, PALETTES, PATTERNS,
    appearance_for_id, classic_appearance, inherit_appearance, validate_appearance, weighted_pick,
)
from omapet.model import Pet
from omapet.presentation import snapshot
from omapet.store import Store

NOW = 1790337600


class AppearanceTests(unittest.TestCase):
    def test_exact_weight_boundaries(self):
        for pool in (PALETTES, PATTERNS):
            self.assertEqual(sum(weight for _, weight, _ in pool), 100)
            self.assertEqual(Counter(weighted_pick(pool, n) for n in range(100)),
                             {key: weight for key, weight, _ in pool})
            for invalid in (-1, 100):
                with self.assertRaises(ValueError):
                    weighted_pick(pool, invalid)
        for species, pool in BREED_COATS.items():
            self.assertEqual(sum(entry[4] for entry in pool), 100, f"{species} coats")
        for species, pool in BREED_PATTERNS.items():
            self.assertEqual(sum(entry[1] for entry in pool), 100, f"{species} patterns")

    def test_assignment_is_stable_and_breed_authentic(self):
        identity = UUID("12345678-1234-4678-9234-567812345678")
        for species in ("dog", "labrador", "golden", "poodle", "pug", "cat"):
            with self.subTest(species=species):
                with mock.patch("omapet.model.uuid.uuid4", return_value=identity):
                    pet = Pet.create(NOW, species=species)
                self.assertEqual(pet.appearance, appearance_for_id(str(identity), species))
                self.assertEqual(pet.appearance["version"], 2)
                validate_appearance(pet.appearance)
                valid_coats = {c[0] for c in BREED_COATS[species]}
                valid_pats = {p[0] for p in BREED_PATTERNS[species]}
                self.assertIn(pet.appearance["palette"], valid_coats)
                self.assertIn(pet.appearance["pattern"], valid_pats)
                self.assertEqual(len(pet.appearance["genes"]["coat"]), 2)
        # Multiple coats and patterns appear across random UUIDs
        coats = {appearance_for_id(str(UUID(int=i)), "cat")["palette"] for i in range(400)}
        self.assertGreaterEqual(len(coats), 6)

    def test_mendelian_inheritance_blending_and_recessive_throwbacks(self):
        parent_a = appearance_for_id(str(UUID(int=10)), "dog")
        parent_b = appearance_for_id(str(UUID(int=20)), "dog")
        # Force both parents to visibly be solid, but both carry speckled recessively
        parent_a["pattern"] = "solid"
        parent_a["genes"]["pattern"] = ["solid", "speckled"]
        parent_b["pattern"] = "solid"
        parent_b["genes"]["pattern"] = ["solid", "speckled"]
        children = [inherit_appearance(parent_a, parent_b, str(UUID(int=1000 + i)), "dog", harmony=0.5)
                    for i in range(120)]
        for child in children:
            validate_appearance(child)
        # Recessive throwback: solid x solid carriers produce speckled offspring!
        self.assertTrue(any(c["pattern"] == "speckled" for c in children))
        # Higher harmony yields more rare/mythic/shimmer outcomes over many rolls
        low_harmony = [inherit_appearance(parent_a, parent_b, str(UUID(int=2000 + i)), "dog", harmony=0.0)
                       for i in range(200)]
        high_harmony = [inherit_appearance(parent_a, parent_b, str(UUID(int=2000 + i)), "dog", harmony=1.0)
                        for i in range(200)]
        low_rare = sum(c["rarity"] in ("rare", "mythic") for c in low_harmony)
        high_rare = sum(c["rarity"] in ("rare", "mythic") for c in high_harmony)
        self.assertGreater(high_rare, low_rare)

    def test_existing_species_keep_classic_and_defaults_are_independent(self):
        for species in ("dog", "blob"):
            state = Pet.create(NOW, species=species).to_dict()
            del state["appearance"]
            a, b = Pet(**state), Pet(**state)
            self.assertEqual(a.appearance, classic_appearance())
            a.appearance["palette"] = "silver"
            self.assertEqual(b.appearance, classic_appearance())

    def test_coat_survives_actions_restart_backup_and_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "pet.sqlite3"
            store = Store(path)
            pet, *_ = store.transact(NOW)
            with mock.patch("omapet.model.appearance_for_id", side_effect=AssertionError("re-rolled")):
                after, history, *_ = Store(path).transact(NOW + 60, action="pet")
            self.assertEqual(after.appearance, pet.appearance)
            data = snapshot(after, history, NOW + 60)
            self.assertEqual(data["appearance"], pet.appearance)
            self.assertIn("label", data["coat"])
            data["appearance"]["palette"] = "classic"
            self.assertEqual(after.appearance, pet.appearance)
            backup = Path(directory) / "backup.sqlite3"
            store.backup(backup)
            restored, *_ = Store(backup).transact(NOW + 60)
            self.assertEqual(restored.appearance, pet.appearance)

    def test_legacy_upgrade_is_transactional_and_invalid_identity_is_not_rewritten(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Store(Path(directory) / "pet.sqlite3")
            pet, *_ = store.transact(NOW)
            legacy = pet.to_dict()
            del legacy["appearance"]
            with store.connect() as db:
                db.execute("UPDATE pets SET state=?", (json.dumps(legacy),))
            with self.assertRaises(ValueError):
                store.transact(NOW + 60, action="unknown")
            with store.connect() as db:
                self.assertEqual(json.loads(db.execute("SELECT state FROM pets").fetchone()[0]), legacy)
            upgraded, *_ = store.transact(NOW)
            self.assertEqual(upgraded.appearance, classic_appearance())
            for bad in (None, {}, {"version": 2, "palette": "honey", "pattern": "solid"},
                        {"version": 1, "palette": "missing", "pattern": "solid"},
                        {"version": 1, "palette": "honey", "pattern": "missing"}):
                state = json.dumps(legacy | {"appearance": bad})
                with store.connect() as db:
                    db.execute("UPDATE pets SET state=?", (state,))
                    events = db.execute("SELECT COUNT(*) FROM events").fetchone()[0]
                with self.assertRaises(ValueError):
                    store.transact(NOW + 60, action="pet")
                with store.connect() as db:
                    self.assertEqual(db.execute("SELECT state FROM pets").fetchone()[0], state)
                    self.assertEqual(db.execute("SELECT COUNT(*) FROM events").fetchone()[0], events)

    def test_version_one_room_upgrade_persists_only_after_success(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Store(Path(directory) / "pet.sqlite3")
            pet, *_ = store.transact(NOW)
            legacy = pet.to_dict() | {"room": {"version": 1, "style": "night"}}
            with store.connect() as db:
                db.execute("UPDATE pets SET state=?", (json.dumps(legacy),))
            with self.assertRaises(ValueError):
                store.transact(NOW + 60, action="unknown")
            with store.connect() as db:
                self.assertEqual(json.loads(db.execute("SELECT state FROM pets").fetchone()[0]), legacy)
            upgraded, *_ = store.transact(NOW)
            self.assertEqual(upgraded.room, {"version": 3, "style": "night", "keepsake": "none", "furniture": [], "placed": []})
