import concurrent.futures
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import time
import unittest
from unittest import mock
from uuid import UUID

from hearthpet.engine import PERSONALITY, advance, act, HOUR
from hearthpet.model import PERSONALITIES, SIGNATURE_TRICKS, Pet, personality_for_id
from hearthpet.notifications import send
from hearthpet.presentation import snapshot, waybar
from hearthpet.store import Store

NOW = datetime(2026, 9, 25, 12, tzinfo=timezone.utc).timestamp()


class SimulationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old_tz = os.environ.get("TZ")
        os.environ["TZ"] = "UTC"
        time.tzset()

    @classmethod
    def tearDownClass(cls):
        if cls.old_tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = cls.old_tz
        time.tzset()

    def tick(self, p, minutes):
        events = []
        for _ in range(minutes):
            events += advance(p, p.updated_at + 60)
        return events

    def test_elapsed_not_number_of_polls(self):
        a, b = Pet.create(NOW), Pet.create(NOW)
        for seconds in range(1, 121):
            advance(a, NOW + seconds)
        advance(b, NOW + 120)
        for key in ("hunger", "energy", "happiness", "updated_at"):
            self.assertAlmostEqual(getattr(a, key), getattr(b, key))

    def test_call_deadline_and_one_mistake_per_episode(self):
        p = Pet.create(NOW)
        p.hunger = 65
        events = self.tick(p, 180)
        hungry = [e for e in events if e["need"] == "hunger"]
        self.assertEqual([e["kind"] for e in hungry], ["NEED_OPENED", "CARE_MISTAKE"])
        self.assertEqual(hungry[1]["at"] - hungry[0]["at"], HOUR)
        events, _ = act(p, "feed", p.updated_at)
        self.assertTrue(any(e["kind"] == "CARE_RECOVERY" for e in events))
        self.assertNotIn("hunger", p.calls)

    def test_treat_resolves_hunger_call(self):
        p = Pet.create(NOW)
        p.hunger = 70
        self.tick(p, 1)
        events, _ = act(p, "treat", p.updated_at)
        self.assertTrue(any(e["kind"] == "CARE_SUCCESS" and e["need"] == "hunger" for e in events))
        self.assertNotIn("hunger", p.calls)

    def test_passive_recovery_resolves_health_call(self):
        p = Pet.create(NOW)
        p.health = 50
        p.hunger = 20
        p.cleanliness = 90
        p.calls["health"] = {"opened_at": NOW - HOUR, "deadline": NOW + HOUR, "missed": False}
        events = self.tick(p, 1)
        self.assertTrue(any(e["kind"] == "CARE_SUCCESS" and e["need"] == "health" for e in events))
        self.assertNotIn("health", p.calls)

    def test_answer_attention_before_deadline(self):
        p = Pet.create(NOW)
        p.next_attention = NOW
        self.tick(p, 1)
        events, _ = act(p, "play", NOW + 120)
        self.assertTrue(any(e["kind"] == "CARE_SUCCESS" and e["need"] == "attention" for e in events))
        self.assertNotIn("attention", p.calls)

    def test_vacation_capped_and_no_offline_mistakes(self):
        p = Pet.create(NOW)
        p.next_attention = NOW
        self.tick(p, 1)
        events = advance(p, NOW + 30 * 86400)
        self.assertLess(p.hunger, 30)
        self.assertGreater(p.health, 90)
        self.assertFalse(any(e["kind"] == "CARE_MISTAKE" for e in events))
        self.assertGreater(p.calls["attention"]["deadline"], NOW + 30 * 86400)
        self.assertEqual(p.stage, "adult")

    def test_clock_rollback_preserves_timestamp(self):
        p = Pet.create(NOW)
        original = p.to_dict()
        self.assertEqual(advance(p, NOW - 86400), [])
        self.assertEqual(p.to_dict(), original)

    def test_sleep_recovers_energy_and_pauses_attention(self):
        p = Pet.create(NOW)
        p.energy = 30
        p.next_attention = NOW
        self.tick(p, 1)
        act(p, "sleep", p.updated_at)
        events = self.tick(p, 120)
        self.assertGreater(p.energy, 50)
        self.assertFalse(any(e["kind"] == "CARE_MISTAKE" for e in events))
        _, message = act(p, "play", p.updated_at)
        self.assertIn("asleep", message)

    def test_night_sleep_and_morning_wake(self):
        p = Pet.create(NOW + 11 * HOUR - 60)
        self.tick(p, 1)
        self.assertTrue(p.sleeping)
        self.tick(p, 8 * 60)
        self.assertFalse(p.sleeping)

    def test_dirty_sleep_is_one_mistake(self):
        p = Pet.create(NOW)
        p.cleanliness = 20
        events, _ = act(p, "sleep", NOW)
        act(p, "wake", NOW + 11)
        more, _ = act(p, "sleep", NOW + 22)
        self.assertEqual(sum(e["kind"] == "CARE_MISTAKE" for e in events + more), 1)

    def test_action_cooldown_and_recoverability(self):
        p = Pet.create(NOW)
        act(p, "pet", NOW)
        affection = p.affection
        act(p, "pet", NOW + 1)
        self.assertEqual(p.affection, affection)
        p.health = 20
        act(p, "medicine", NOW)
        self.assertEqual(p.health, 45)
        p.hunger = 99
        self.tick(p, 300)
        self.assertGreaterEqual(p.health, 20)

    def test_species_and_name_validation(self):
        for kwargs in ({"species": "dragon"}, {"name": ""}, {"name": "x\ny"}):
            with self.assertRaises(ValueError):
                Pet.create(NOW, **kwargs)
        self.assertEqual(Pet.create(NOW).species, "dog")
        self.assertEqual(Pet.create(NOW, species="blob").species, "blob")

    def test_personality_is_deterministic_and_validated(self):
        ids = ("00000000-0000-0000-0000-000000000000",
               "00000000-0000-0000-0000-000000000001",
               "00000000-0000-0000-0000-000000000002")
        self.assertEqual([personality_for_id(pet_id) for pet_id in ids], list(PERSONALITIES))
        with mock.patch("hearthpet.model.uuid.uuid4", return_value=UUID(ids[1])):
            self.assertEqual(Pet.create(NOW).personality, "cozy")
        pet = Pet.create(NOW)
        self.assertEqual((pet.training, pet.trick), (0, ""))
        with self.assertRaises(ValueError):
            Pet(**(pet.to_dict() | {"personality": "unknown"}))
        with self.assertRaises(ValueError):
            Pet(**(pet.to_dict() | {"training": 4}))
        with self.assertRaises(ValueError):
            Pet(**(pet.to_dict() | {"trick": "spin"}))
        with self.assertRaises(ValueError):
            Pet(**(pet.to_dict() | {"training": 3}))

    def test_fetch_personality_effects_and_attention_recovery(self):
        effects = {
            "curious": (16, -8, 3, 3 * HOUR),
            "cozy": (12, -6, 4, 5 * HOUR),
            "bouncy": (20, -12, 2, 2 * HOUR),
        }
        for personality, (happiness, energy, affection, attention_delay) in effects.items():
            with self.subTest(personality=personality):
                pet = Pet.create(NOW)
                pet.personality = personality
                pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
                events, message = act(pet, "fetch", NOW)
                self.assertIn("imaginary ball", message)
                self.assertEqual(pet.happiness, 75 + happiness)
                self.assertEqual(pet.energy, 85 + energy)
                self.assertEqual(pet.affection, 15 + affection)
                self.assertEqual(pet.next_attention, NOW + attention_delay)
                self.assertNotIn("attention", pet.calls)
                self.assertTrue(any(event["kind"] == "CARE_SUCCESS" for event in events))

    def test_fetch_respects_sleep_and_cooldown(self):
        pet = Pet.create(NOW)
        pet.sleeping = True
        _, message = act(pet, "fetch", NOW)
        self.assertIn("asleep", message)
        pet.sleeping = False
        act(pet, "fetch", NOW)
        happiness = pet.happiness
        _, message = act(pet, "fetch", NOW + 1)
        self.assertIn("still enjoying", message)
        self.assertEqual(pet.happiness, happiness)

    def test_walk_recovers_attention_with_bounded_costs(self):
        pet = Pet.create(NOW)
        pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        events, message = act(pet, "walk", NOW)
        self.assertIn(PERSONALITY[pet.personality]["walk"], message)
        self.assertEqual((pet.happiness, pet.energy, pet.hunger, pet.cleanliness, pet.affection),
                         (89, 77, 24, 87, 18))
        self.assertEqual(pet.next_attention, NOW + 4 * HOUR)
        self.assertNotIn("attention", pet.calls)
        self.assertTrue(any(event["kind"] == "CARE_SUCCESS" for event in events))

    def test_walk_respects_sleep_energy_and_cooldown(self):
        pet = Pet.create(NOW)
        pet.sleeping = True
        _, message = act(pet, "walk", NOW)
        self.assertIn("asleep", message)
        pet.sleeping = False
        pet.energy = 19
        _, message = act(pet, "walk", NOW)
        self.assertIn("more energy", message)
        pet.energy = 85
        act(pet, "walk", NOW)
        happiness = pet.happiness
        _, message = act(pet, "walk", NOW + 1)
        self.assertIn("still enjoying", message)
        self.assertEqual(pet.happiness, happiness)

    def test_training_learns_and_performs_signature_tricks(self):
        for personality, trick in SIGNATURE_TRICKS.items():
            with self.subTest(personality=personality):
                pet = Pet.create(NOW)
                pet.personality = personality
                events = []
                for session in range(3):
                    new_events, _ = act(pet, "train", NOW + session * 15 * 60)
                    events.extend(new_events)
                self.assertEqual((pet.training, pet.trick), (3, trick))
                self.assertTrue(any(event["kind"] == "TRICK_LEARNED" for event in events))
                happiness, energy, affection = pet.happiness, pet.energy, pet.affection
                _, message = act(pet, "train", NOW + 45 * 60)
                self.assertIn(PERSONALITY[personality]["perform"], message)
                self.assertEqual((pet.happiness, pet.energy, pet.affection),
                                 (happiness + 6, energy - 3, affection + 2))

    def test_training_respects_sleep_energy_and_cooldown(self):
        pet = Pet.create(NOW)
        pet.sleeping = True
        _, message = act(pet, "train", NOW)
        self.assertIn("asleep", message)
        pet.sleeping = False
        pet.energy = 19
        _, message = act(pet, "train", NOW)
        self.assertIn("more energy", message)
        pet.energy = 85
        act(pet, "train", NOW)
        _, message = act(pet, "train", NOW + 1)
        self.assertIn("still enjoying", message)

    def test_dog_animation_moods_follow_interactions(self):
        pet = Pet.create(NOW)
        self.assertEqual(pet.species, "dog")
        act(pet, "fetch", NOW)
        self.assertEqual(snapshot(pet, [], NOW)["mood"], "fetch")
        act(pet, "walk", NOW)
        self.assertEqual(snapshot(pet, [], NOW)["mood"], "walk")
        for session in range(3):
            act(pet, "train", NOW + session * 15 * 60)
        self.assertEqual(snapshot(pet, [], NOW + 30 * 60)["mood"], "trick")
        act(pet, "sleep", NOW + 30 * 60 + 1)
        self.assertEqual(snapshot(pet, [], NOW + 30 * 60 + 1)["mood"], "sleep")

    def test_waybar_escapes_user_text(self):
        p = Pet.create(NOW, "<Biscuit>")
        self.assertIn("&lt;Biscuit&gt;", waybar(snapshot(p, [], NOW))["tooltip"])

    def test_snapshot_exposes_personality(self):
        pet = Pet.create(NOW)
        data = snapshot(pet, [], NOW)
        self.assertEqual(data["personality"], pet.personality)
        self.assertEqual((data["training"], data["trick"]), (0, ""))


class StorageTests(unittest.TestCase):
    def setUp(self):
        old_tz = os.environ.get("TZ")
        os.environ["TZ"] = "UTC"
        time.tzset()
        def restore_timezone():
            if old_tz is None:
                os.environ.pop("TZ", None)
            else:
                os.environ["TZ"] = old_tz
            time.tzset()
        self.addCleanup(restore_timezone)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "pet.sqlite3"
        self.store = Store(self.path)

    def test_roundtrip_and_restart_elapsed(self):
        p, *_ = self.store.transact(NOW, name="Crumb")
        other, history, *_ = Store(self.path).transact(NOW + 3600)
        self.assertEqual(other.id, p.id)
        self.assertEqual(other.name, "Crumb")
        self.assertGreater(other.hunger, p.hunger)
        self.assertTrue(any(e["kind"] == "BIRTH" for e in history))

    def test_personality_persists_through_fetch_transaction(self):
        pet, *_ = self.store.transact(NOW)
        after, history, message, _ = Store(self.path).transact(NOW, action="fetch")
        self.assertEqual(after.personality, pet.personality)
        self.assertIn("imaginary ball", message)
        self.assertTrue(any(event["kind"] == "ACTION" and event["need"] == "fetch" for event in history))

    def test_cli_fetch_exposes_personality(self):
        result = subprocess.run([Path(__file__).parent.parent / "pet", "--db", str(self.path), "--json", "fetch"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertIn(data["personality"], PERSONALITIES)
        self.assertEqual(data["history"][0]["need"], "fetch")

    def test_walk_persists_through_cli(self):
        result = subprocess.run([Path(__file__).parent.parent / "pet", "--db", str(self.path), "--json", "walk"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["mood"], "walk")
        self.assertEqual(data["history"][0]["need"], "walk")

    def test_training_persists_and_cli_exposes_trick_state(self):
        self.store.transact(NOW)
        for session in range(3):
            pet, history, _, _ = self.store.transact(NOW + session * 15 * 60, action="train")
        self.assertEqual(pet.trick, SIGNATURE_TRICKS[pet.personality])
        self.assertTrue(any(event["kind"] == "TRICK_LEARNED" for event in history))
        result = subprocess.run([Path(__file__).parent.parent / "pet", "--db", str(self.path), "--json", "status"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual((data["training"], data["trick"]), (3, pet.trick))

    def test_invalid_action_rolls_back(self):
        self.store.transact(NOW)
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 3600, action="unknown")
        p, _, _, _ = self.store.transact(NOW)
        self.assertEqual(p.updated_at, NOW)

    def test_concurrent_clicks_share_cooldown(self):
        self.store.transact(NOW)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(lambda _: Store(self.path).transact(NOW, action="pet"), range(16)))
        p, history, *_ = self.store.transact(NOW)
        self.assertEqual(p.affection, 17)
        self.assertEqual(sum(e["kind"] == "ACTION" for e in history), 1)

    def test_corrupt_save_is_never_replaced(self):
        bad = Path(self.temp.name) / "broken.sqlite3"
        bad.write_bytes(b"this is the only copy of my pet")
        with self.assertRaises(sqlite3.DatabaseError):
            Store(bad)
        self.assertEqual(bad.read_bytes(), b"this is the only copy of my pet")

    def test_newer_schema_rejected(self):
        with sqlite3.connect(self.path) as db:
            db.execute("PRAGMA user_version=99")
        with self.assertRaises(ValueError):
            Store(self.path)

    def test_notification_claimed_once(self):
        p, *_ = self.store.transact(NOW)
        p.hunger = 65
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(p.to_dict()),))
        _, _, _, notice = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNotNone(notice)
        _, _, _, duplicate = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNone(duplicate)

    def test_answered_call_is_not_notified_later(self):
        p, *_ = self.store.transact(NOW)
        p.hunger = 70
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(p.to_dict()),))
        p, _, _, _ = self.store.transact(NOW + 60, action="feed")
        self.assertNotIn("hunger", p.calls)
        _, _, _, notice = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNone(notice)

    def test_offline_return_history_is_reverse_chronological(self):
        start = NOW + 10 * HOUR + 55 * 60
        self.store.transact(start)
        _, history, _, _ = self.store.transact(start + 10 * HOUR)
        timestamps = [event["at"] for event in history]
        self.assertEqual(timestamps, sorted(timestamps, reverse=True))
        self.assertEqual(history[0]["kind"], "RETURN")

    def test_mute_persists(self):
        self.store.transact(NOW, notifications=False)
        p, *_ = Store(self.path).transact(NOW)
        self.assertFalse(p.settings["notifications"])

    def test_backup_is_restorable_and_never_overwrites(self):
        original, *_ = self.store.transact(NOW, name="Crumb")
        backup = Path(self.temp.name) / "crumb.sqlite3"
        self.assertEqual(self.store.backup(backup), backup)
        restored, history, *_ = Store(backup).transact(NOW)
        self.assertEqual(restored.id, original.id)
        self.assertTrue(any(event["kind"] == "BIRTH" for event in history))
        with self.assertRaises(FileExistsError):
            self.store.backup(backup)

    def test_backup_cli_reports_destination(self):
        self.store.transact(NOW)
        backup = Path(self.temp.name) / "pet-backup.sqlite3"
        result = subprocess.run([Path(__file__).parent.parent / "pet", "--db", str(self.path),
                                 "--json", "backup", str(backup)], text=True, capture_output=True,
                                check=True)
        self.assertEqual(json.loads(result.stdout)["backup"], str(backup))
        self.assertTrue(backup.is_file())

    def test_cli_history_includes_events_beyond_popup_limit(self):
        pet, *_ = self.store.transact(NOW)
        for minute in range(1, 22):
            self.store.transact(NOW + minute * 61, action="pet")
        self.assertGreater(len(self.store.history(pet.id)), 20)
        result = subprocess.run([Path(__file__).parent.parent / "pet", "--db", str(self.path), "history"],
                                text=True, capture_output=True, check=True)
        self.assertGreater(len(result.stdout.splitlines()), 20)


class NotificationTests(unittest.TestCase):
    def test_send_uses_low_urgency_notification(self):
        with mock.patch("hearthpet.notifications.shutil.which", return_value="/usr/bin/notify-send"), \
             mock.patch("hearthpet.notifications.subprocess.run") as run:
            send("Biscuit brought you an imaginary ball.")
        run.assert_called_once_with(
            ["notify-send", "--app-name=Hearth Pet", "--urgency=low", "--expire-time=8000",
             "--", "A little visitor", "Biscuit brought you an imaginary ball."],
            timeout=3, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def test_send_failure_does_not_escape(self):
        with mock.patch("hearthpet.notifications.shutil.which", return_value="/usr/bin/notify-send"), \
             mock.patch("hearthpet.notifications.subprocess.run", side_effect=OSError):
            send("Biscuit brought you an imaginary ball.")


class InstallerTests(unittest.TestCase):
    def test_install_requires_omarchy_before_creating_files(self):
        project = Path(__file__).parent.parent
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / "config"),
                                "PATH": "/nonexistent"}
            result = subprocess.run(["/bin/bash", project / "hearth-install", "install"], env=env,
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 127)
            self.assertIn("requires the Omarchy", result.stderr)
            self.assertFalse((home / "config/omarchy/plugins/local.hearth-pet").exists())

    def test_install_rejects_unsafe_database_before_creating_files(self):
        project = Path(__file__).parent.parent
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            bin_dir = home / "bin"
            bin_dir.mkdir()
            fake_omarchy = bin_dir / "omarchy"
            fake_omarchy.write_text("#!/usr/bin/env bash\n")
            fake_omarchy.chmod(0o755)
            env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / "config"),
                                "PATH": f"{bin_dir}:{os.environ['PATH']}"}
            for database in ("bad|save.sqlite", r"bad\save.sqlite"):
                with self.subTest(database=database):
                    result = subprocess.run([project / "hearth-install", "install", "--db", database],
                                            env=env, text=True, capture_output=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("unsupported characters", result.stderr)
                    self.assertFalse((home / "config/omarchy/plugins/local.hearth-pet").exists())

    def test_install_and_uninstall_are_self_contained_and_preserve_save(self):
        project = Path(__file__).parent.parent
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            bin_dir = home / "bin"
            bin_dir.mkdir()
            commands = home / "commands"
            fake_omarchy = bin_dir / "omarchy"
            fake_omarchy.write_text("""#!/usr/bin/env bash
printf '%s\\n' \"$*\" >> \"$HOME/commands\"
if [[ \"$1 $2\" == \"plugin remove\" ]]; then
    rm -rf \"${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/plugins/local.hearth-pet\"
fi
""")
            fake_omarchy.chmod(0o755)
            fake_shell = bin_dir / "omarchy-shell"
            fake_shell.write_text("""#!/usr/bin/env bash
printf '%s\\n' "$*" >> "$HOME/commands"
""")
            fake_shell.chmod(0o755)
            shell_config = home / "config/omarchy/shell.json"
            shell_config.parent.mkdir(parents=True)
            shell_config.write_text('{"bar": {}}')
            database = home / "pet.sqlite3"
            env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / "config"),
                                "PATH": f"{bin_dir}:{os.environ['PATH']}"}
            result = subprocess.run([project / "hearth-install", "install", "--db", str(database)],
                                    env=env, text=True, capture_output=True, check=True)
            self.assertIn("Installed local.hearth-pet", result.stdout)
            plugin = home / "config/omarchy/plugins/local.hearth-pet"
            self.assertTrue((plugin / "hearthpet/engine.py").is_file())
            self.assertTrue((plugin / "assets/Blob.js").is_file())
            self.assertTrue((plugin / "assets/Dog.js").is_file())
            self.assertTrue((plugin / "assets/Coat.js").is_file())
            self.assertTrue((plugin / "hearthpet/appearance.py").is_file())
            self.assertFalse((plugin / "hearthpet/__pycache__").exists())
            self.assertNotIn(str(project), (plugin / "Service.qml").read_text())
            subprocess.run([plugin / "pet", "--db", str(database), "status"], env=env,
                           stdout=subprocess.DEVNULL, check=True)
            self.assertTrue(database.is_file())
            self.assertTrue(list(shell_config.parent.glob("shell.json.hearth-pet.bak.*")))
            unsafe = subprocess.run([project / "hearth-install", "install", "--replace", "--db", "bad|save.sqlite"],
                                    env=env, text=True, capture_output=True)
            self.assertEqual(unsafe.returncode, 2)
            self.assertTrue(plugin.is_dir())
            self.assertNotIn("plugin remove", commands.read_text())
            subprocess.run([project / "hearth-install", "install", "--replace", "--db", str(database)],
                           env=env, stdout=subprocess.DEVNULL, check=True)
            subprocess.run([project / "hearth-install", "uninstall"], env=env,
                           stdout=subprocess.DEVNULL, check=True)
            self.assertFalse(plugin.exists())
            self.assertTrue(database.is_file())
            self.assertIn("plugin validate", commands.read_text())
            self.assertIn("plugin enable", commands.read_text())
            self.assertIn("plugin remove", commands.read_text())
            self.assertIn("shell rescanPlugins", commands.read_text())
            self.assertIn("restart shell", commands.read_text())


if __name__ == "__main__":
    unittest.main()
