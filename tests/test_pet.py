import concurrent.futures
from datetime import datetime, timezone
import gc
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
import warnings
from unittest import mock
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from omapet.engine import PERSONALITY, advance, act, HOUR
from omapet.model import KEEPSAKES, PERSONALITIES, SIGNATURE_TRICKS, TOYS, Pet, default_inventory, default_room, personality_for_id, room_for_id
from omapet.notifications import send
from omapet.presentation import snapshot, waybar
from omapet.store import Store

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

    def test_gentle_wish_fades_without_mistakes_or_sickness(self):
        p = Pet.create(NOW)
        p.hunger = 65
        events = self.tick(p, 180)
        hungry = [e for e in events if e["need"] == "hunger"]
        self.assertEqual([e["kind"] for e in hungry], ["NEED_OPENED"])
        self.assertFalse(any(e["kind"] == "CARE_MISTAKE" for e in events))
        self.assertEqual(p.health, 100)
        self.assertNotIn("hunger", p.calls)
        self.assertLess(p.hunger, 65)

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

    def test_dirty_sleep_produces_no_care_mistake(self):
        p = Pet.create(NOW)
        p.cleanliness = 20
        events, _ = act(p, "sleep", NOW)
        act(p, "wake", NOW + 11)
        more, _ = act(p, "sleep", NOW + 22)
        self.assertEqual(sum(e["kind"] == "CARE_MISTAKE" for e in events + more), 0)

    def test_action_cooldown_and_cozy_health_stay_safe(self):
        p = Pet.create(NOW)
        act(p, "pet", NOW)
        affection = p.affection
        act(p, "pet", NOW + 1)
        self.assertEqual(p.affection, affection)
        _, msg = act(p, "medicine", NOW)
        self.assertIn("no medicine needed", msg)
        p.hunger = 99
        self.tick(p, 300)
        self.assertEqual(p.health, 100)

    def test_species_and_name_validation(self):
        for kwargs in ({"species": "dragon"}, {"name": ""}, {"name": "x\ny"}):
            with self.assertRaises(ValueError):
                Pet.create(NOW, **kwargs)
        for species in ("dog", "labrador", "golden", "poodle", "pug", "cat", "blob"):
            self.assertEqual(Pet.create(NOW, species=species).species, species)

    def test_personality_is_deterministic_and_validated(self):
        ids = ("00000000-0000-0000-0000-000000000000",
               "00000000-0000-0000-0000-000000000001",
               "00000000-0000-0000-0000-000000000002")
        self.assertEqual([personality_for_id(pet_id) for pet_id in ids], list(PERSONALITIES))
        with mock.patch("omapet.model.uuid.uuid4", return_value=UUID(ids[1])):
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

    def test_room_defaults_for_legacy_saves_and_validates(self):
        pet = Pet.create(NOW)
        legacy = pet.to_dict()
        del legacy["room"]
        self.assertEqual(Pet(**legacy).room, default_room())
        version_one = {"version": 1, "style": "cozy"}
        self.assertEqual(Pet(**(pet.to_dict() | {"room": version_one})).room,
                         {"version": 3, "style": "cozy", "keepsake": "none", "furniture": [], "placed": []})
        version_two = {"version": 2, "style": "night", "keepsake": "lamp"}
        self.assertEqual(Pet(**(pet.to_dict() | {"room": version_two})).room,
                         {"version": 3, "style": "night", "keepsake": "lamp", "furniture": [], "placed": []})
        for room in (None, {}, {"version": 2, "style": "sunny"},
                     {"version": 1, "style": "missing"},
                     {"version": True, "style": "sunny"},
                      {"version": 2, "style": "sunny", "keepsake": "missing"}):
            with self.subTest(room=room), self.assertRaises(ValueError):
                Pet(**(pet.to_dict() | {"room": room}))

    def test_legacy_decor_migrates_to_toys_on_load(self):
        pet = Pet.create(NOW)
        pet.room["furniture"] = ["cushion", "shelf", "stool"]
        pet.room["placed"] = ["cushion"]
        restored = Pet(**pet.to_dict())
        self.assertEqual(restored.room["furniture"], [])
        self.assertEqual(restored.room["placed"], [])
        self.assertEqual(set(restored.inventory["items"]), {"ball", "squeaky", "feather", "yarn"})
        with self.assertRaises(ValueError):
            act(restored, "buy", NOW, "cushion")
        with self.assertRaises(ValueError):
            act(restored, "place", NOW, "cushion")

    def test_keepsake_is_uuid_derived_and_cosmetic(self):
        pet_id = "00000000-0000-0000-0000-000000000001"
        self.assertEqual(room_for_id(pet_id), room_for_id(pet_id))
        self.assertIn(room_for_id(pet_id)["keepsake"], KEEPSAKES)
        with mock.patch("omapet.model.uuid.uuid4", return_value=UUID(pet_id)):
            pet = Pet.create(NOW)
        needs = tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"))
        self.assertEqual(pet.room, room_for_id(pet_id))
        self.assertEqual(tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")), needs)

    def test_inventory_defaults_and_validates(self):
        pet = Pet.create(NOW)
        legacy = pet.to_dict()
        del legacy["inventory"]
        self.assertEqual(Pet(**legacy).inventory, default_inventory())
        for inventory in (None, {}, {"version": 1, "buttons": 0, "items": [], "selected": "ball", "last_button_day": ""},
                          {"version": 1, "buttons": True, "items": ["ball"], "selected": "ball", "last_button_day": ""},
                          {"version": 1, "buttons": 0, "items": ["ball", "ball"], "selected": "ball", "last_button_day": ""},
                          {"version": 1, "buttons": 0, "items": ["ball"], "selected": "rope", "last_button_day": ""},
                          {"version": 1, "buttons": 0, "items": ["ball"], "selected": "ball", "last_button_day": "not-a-day"}):
            with self.subTest(inventory=inventory), self.assertRaises(ValueError):
                Pet(**(pet.to_dict() | {"inventory": inventory}))

    def test_answered_wishes_grant_up_to_three_buttons_per_local_day(self):
        pet = Pet.create(NOW)
        for i in range(4):
            pet.calls["attention"] = {"opened_at": NOW + i * 400, "deadline": NOW + i * 400 + HOUR, "missed": False}
            pet.energy = 85
            act(pet, "walk", NOW + i * 400)
        self.assertEqual(pet.inventory["buttons"], 3)
        pet.calls["attention"] = {"opened_at": NOW + 24 * HOUR, "deadline": NOW + 25 * HOUR, "missed": False}
        act(pet, "walk", NOW + 24 * HOUR)
        self.assertEqual(pet.inventory["buttons"], 4)

    def test_buy_and_select_toys_are_cosmetic(self):
        pet = Pet.create(NOW)
        pet.inventory["buttons"] = TOYS["rope"]["price"]
        needs = tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"))
        events, message = act(pet, "buy", NOW, "rope")
        self.assertIn("rope", message)
        self.assertEqual(pet.inventory, {"version": 1, "buttons": 0, "items": ["ball", "rope"], "selected": "rope", "last_button_day": "", "daily_buttons": 0})
        self.assertTrue(any(event["kind"] == "TOY_ADDED" for event in events))
        self.assertEqual(tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")), needs)
        act(pet, "select", NOW, "ball")
        self.assertEqual(pet.inventory["selected"], "ball")
        _, message = act(pet, "buy", NOW, "bell")
        self.assertIn("needs 3 buttons", message)
        with self.assertRaises(ValueError):
            act(pet, "select", NOW, "missing")

    def test_room_cycles_without_changing_care(self):
        pet = Pet.create(NOW)
        pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        needs = tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"))
        next_attention = pet.next_attention
        events, message = act(pet, "room", NOW)
        self.assertEqual(pet.room["style"], "cozy")
        self.assertIn("cozy room", message)
        self.assertEqual(tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")), needs)
        self.assertIn("attention", pet.calls)
        self.assertEqual(pet.next_attention, next_attention)
        self.assertEqual(events[-1]["need"], "room")
        pet.sleeping = True
        act(pet, "room", NOW)
        self.assertEqual(pet.room["style"], "night")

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
                pet.preferences["favorite_toy"] = "rope"
                pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
                events, message = act(pet, "fetch", NOW)
                self.assertIn("ball", message)
                self.assertEqual(pet.happiness, 75 + happiness)
                self.assertEqual(pet.energy, 85 + energy)
                # +2 bonus bond from answering the gentle wish
                self.assertEqual(pet.affection, 15 + affection + 2)
                self.assertEqual(pet.next_attention, NOW + attention_delay)
                self.assertNotIn("attention", pet.calls)
                self.assertTrue(any(event["kind"] == "CARE_SUCCESS" for event in events))

    def test_treat_pantry_discovers_favorite_and_boosts_bond(self):
        pet = Pet.create(NOW)
        fav = pet.preferences["favorite_treat"]
        other = "catnip" if fav != "catnip" else "biscuit"
        self.assertFalse(pet.preferences["treat_known"])
        start_bond = pet.affection
        events, msg = act(pet, "treat", NOW, other)
        self.assertFalse(pet.preferences["treat_known"])
        self.assertEqual(pet.affection, start_bond + 3)
        self.assertFalse(any(e["kind"] == "FAVORITE_FOUND" for e in events))
        events, msg = act(pet, "treat", NOW + 6 * 60, fav)
        self.assertTrue(pet.preferences["treat_known"])
        self.assertEqual(pet.affection, start_bond + 3 + 7)
        self.assertIn("Favorite treat discovered", msg)
        self.assertTrue(any(e["kind"] == "FAVORITE_FOUND" for e in events))
        data = snapshot(pet, [], NOW + 6 * 60)
        self.assertEqual(data["preferences"]["favorite_treat"], fav)
        self.assertTrue(data["preferences"]["treat_known"])

    def test_action_events_record_bond_gain(self):
        pet = Pet.create(NOW)
        events, _ = act(pet, "pet", NOW)
        action = [e for e in events if e["kind"] == "ACTION"]
        self.assertEqual(len(action), 1)
        self.assertEqual(action[0]["bond"], 2)
        # Favorite treat: +3 base +4 favorite, no wish bonus (no call open)
        fav = pet.preferences["favorite_treat"]
        events, _ = act(pet, "treat", NOW + 6 * 60, fav)
        self.assertEqual([e for e in events if e["kind"] == "ACTION"][0]["bond"], 7)
        # Visual-only walk gains nothing and records no ACTION event
        events, _ = act(pet, "walk", NOW + 7 * 60)
        self.assertFalse(any(e["kind"] == "ACTION" for e in events))

    def test_bond_gain_persists_in_history(self):
        with tempfile.TemporaryDirectory() as d:
            store = Store(os.path.join(d, "pet.sqlite3"))
            store.transact(NOW, action="pet")
            history = store.history(store.transact(NOW + 60)[0].id)
            action = [e for e in history if e["kind"] == "ACTION"]
            self.assertEqual(len(action), 1)
            self.assertEqual(action[0]["bond"], 2)

    def test_bond_tiers_in_snapshot(self):
        pet = Pet.create(NOW)
        for val, expected in ((10, "Getting acquainted"), (30, "Cozy pal"), (55, "Best buddy"), (85, "Heart companion")):
            pet.affection = val
            self.assertEqual(snapshot(pet, [], NOW)["bond"]["tier"], expected)

    def test_fetch_respects_sleep_and_cooldown(self):
        pet = Pet.create(NOW)
        pet.sleeping = True
        _, message = act(pet, "fetch", NOW)
        self.assertIn("asleep", message)
        pet.sleeping = False
        act(pet, "fetch", NOW)
        happiness = pet.happiness
        _, message = act(pet, "fetch", NOW + 1)
        self.assertIn("ready in", message)
        self.assertEqual(pet.happiness, happiness)

    def test_walk_recovers_attention_with_bounded_costs(self):
        pet = Pet.create(NOW)
        pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        events, message = act(pet, "walk", NOW)
        self.assertIn(PERSONALITY[pet.personality]["walk"], message)
        # Includes +2 cozy bond bonus for answering the gentle wish
        self.assertEqual((pet.happiness, pet.energy, pet.hunger, pet.cleanliness, pet.affection),
                         (89, 77, 24, 87, 20))
        self.assertEqual(pet.next_attention, NOW + 4 * HOUR)
        self.assertNotIn("attention", pet.calls)
        self.assertTrue(any(event["kind"] == "CARE_SUCCESS" for event in events))
        self.assertEqual(pet.walk_until, NOW + 5 * 60)

    def test_walk_is_visual_only_without_attention(self):
        pet = Pet.create(NOW)
        needs = tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"))
        events, message = act(pet, "walk", NOW)
        self.assertIn("stroll", message)
        self.assertEqual(events, [])
        self.assertEqual(pet.walk_until, NOW + 5 * 60)
        self.assertEqual(tuple(getattr(pet, key) for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")), needs)
        self.assertNotIn("walk", pet.cooldowns)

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
        pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        act(pet, "walk", NOW)
        happiness = pet.happiness
        _, message = act(pet, "walk", NOW + 1)
        self.assertIn("ready in", message)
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
        self.assertIn("ready in", message)

    def test_dog_animation_moods_follow_interactions(self):
        pet = Pet.create(NOW)
        self.assertEqual(pet.species, "dog")
        act(pet, "fetch", NOW)
        self.assertEqual(snapshot(pet, [], NOW)["mood"], "fetch")
        pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        act(pet, "walk", NOW)
        self.assertEqual(snapshot(pet, [], NOW)["mood"], "walk")
        for session in range(3):
            act(pet, "train", NOW + session * 15 * 60)
        self.assertEqual(snapshot(pet, [], NOW + 30 * 60)["mood"], "trick")
        act(pet, "sleep", NOW + 30 * 60 + 1)
        self.assertEqual(snapshot(pet, [], NOW + 30 * 60 + 1)["mood"], "sleep")

    def test_action_moods_are_exposed_for_the_sprite(self):
        for action, mood in {"feed": "eat", "treat": "eat", "pet": "happy", "play": "play",
                             "fetch": "fetch", "walk": "walk", "train": "trick", "clean": "happy",
                              "room": "idle"}.items():
            with self.subTest(action=action):
                pet = Pet.create(NOW)
                if action == "walk":
                    pet.calls["attention"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
                act(pet, action, NOW)
                self.assertEqual(snapshot(pet, [], NOW)["mood"], mood)

    def test_waybar_escapes_user_text(self):
        p = Pet.create(NOW, "<Biscuit>")
        self.assertIn("&lt;Biscuit&gt;", waybar(snapshot(p, [], NOW))["tooltip"])

    def test_snapshot_exposes_personality(self):
        pet = Pet.create(NOW)
        data = snapshot(pet, [], NOW)
        self.assertEqual(data["personality"], pet.personality)
        self.assertEqual((data["training"], data["trick"]), (0, ""))
        self.assertEqual(data["room"], pet.room)
        self.assertEqual(data["inventory"], {key: pet.inventory[key] for key in ("buttons", "items", "selected")})

    def test_status_copy_follows_open_needs_without_changing_state(self):
        pet = Pet.create(NOW)
        pet.calls["hunger"] = {"opened_at": NOW, "deadline": NOW + HOUR, "missed": False}
        hunger = snapshot(pet, [], NOW + 60)
        self.assertEqual(hunger["mood"], "hungry")
        self.assertIn("bowl", hunger["line"])
        self.assertIn("hunger", hunger["calls"])
        self.assertEqual(hunger["missed_calls"], [])

        pet.calls = {"attention": {"opened_at": NOW, "deadline": NOW + 1800, "missed": False}}
        attention = snapshot(pet, [], NOW + 60)
        self.assertEqual(attention["mood"], "attention")
        self.assertIn("toy basket", attention["line"])
        self.assertIn("attention", attention["calls"])
        self.assertEqual(attention["missed_calls"], [])

        pet.sleeping = True
        pet.energy = 30
        sleeping = snapshot(pet, [], NOW + 60)
        self.assertEqual(sleeping["mood"], "sleep")
        self.assertIn("strength", sleeping["line"])

    def test_markup_shaped_pet_name_is_escaped_for_waybar(self):
        p = Pet.create(NOW, '<img src="https://example.invalid/x">')
        record = waybar(snapshot(p, [], NOW))
        self.assertNotIn("<img", record["tooltip"])
        self.assertIn("&lt;img", record["tooltip"])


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
        after, history, message, _, _, _, _ = Store(self.path).transact(NOW, action="fetch")
        self.assertEqual(after.personality, pet.personality)
        self.assertIn("ball", message)
        self.assertTrue(any(event["kind"] == "ACTION" and event["need"] == "fetch" for event in history))

    def test_cli_fetch_exposes_personality(self):
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "fetch"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertIn(data["personality"], PERSONALITIES)
        self.assertEqual(data["history"][0]["need"], "fetch")

    def test_walk_persists_through_cli(self):
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "walk"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["mood"], "idle")
        self.assertGreater(data["walk_until"], NOW)
        self.assertEqual(data["history"][0]["kind"], "BIRTH")

    def test_room_persists_through_cli(self):
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "room"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["room"]["style"], "cozy")
        self.assertEqual(data["history"][0]["need"], "room")
        restored, *_ = Store(self.path).transact(NOW)
        self.assertEqual(restored.room, data["room"])

    def test_inventory_persists_through_cli(self):
        pet, *_ = self.store.transact(NOW)
        pet.inventory["buttons"] = 2
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(pet.to_dict()),))
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "buy", "rope"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["inventory"], {"buttons": 0, "items": ["ball", "rope"], "selected": "rope"})
        self.assertEqual(data["history"][0]["need"], "buy")
        restored, *_ = Store(self.path).transact(NOW)
        self.assertEqual(restored.inventory["selected"], "rope")

    def test_toy_persists_through_cli(self):
        pet, *_ = self.store.transact(NOW)
        pet.inventory["buttons"] = 2
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(pet.to_dict()),))
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "buy", "feather"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data["inventory"]["items"], ["ball", "feather"])
        self.assertEqual(data["inventory"]["selected"], "feather")
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "select", "ball"],
                                text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout)["inventory"]["selected"], "ball")

    def test_training_persists_and_cli_exposes_trick_state(self):
        self.store.transact(NOW)
        for session in range(3):
            pet, history, _, _, _, _, _ = self.store.transact(NOW + session * 15 * 60, action="train")
        self.assertEqual(pet.trick, SIGNATURE_TRICKS[pet.personality])
        self.assertTrue(any(event["kind"] == "TRICK_LEARNED" for event in history))
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "status"],
                                text=True, capture_output=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual((data["training"], data["trick"]), (3, pet.trick))

    def test_egg_roster_hatches_then_requires_a_name(self):
        pet, *_ = self.store.transact(NOW)
        pet.inventory["buttons"] = 10
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(pet.to_dict()),))
        active, history, message, _, roster, codex, _ = self.store.transact(NOW, adopt_species="cat")
        self.assertEqual(active.id, pet.id)
        self.assertEqual(active.inventory["buttons"], 0)
        self.assertEqual(len(roster), 2)
        self.assertEqual(roster[1]["kind"], "egg")
        self.assertIn("dog", codex["species"])
        egg_id = roster[1]["egg"]["id"]
        egg, history, _, notice, roster, _, _ = self.store.transact(NOW + 2 * HOUR, select_pet=egg_id, claim_notice=True)
        self.assertIsInstance(egg, dict)
        self.assertTrue(egg["hatched_at"])
        self.assertIn("has hatched", notice)
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 2 * HOUR, action="pet")
        named, history, message, _, roster, codex, _ = self.store.transact(NOW + 2 * HOUR, hatch_name="Miso")
        self.assertEqual((named.name, named.species), ("Miso", "cat"))
        self.assertIn("cat", codex["species"])
        self.assertIn("hatches", message)
        self.assertEqual([member["kind"] for member in roster], ["pet", "pet"])
        self.assertTrue(any(event["kind"] == "BIRTH" for event in history))

    def test_roster_caps_house_at_four_and_advances_unselected_pets(self):
        pet, *_ = self.store.transact(NOW)
        pet.inventory["buttons"] = 40
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(pet.to_dict()),))
        _, _, _, _, roster, _, _ = self.store.transact(NOW, adopt_species="random")
        _, _, _, _, roster, _, _ = self.store.transact(NOW, adopt_species="dog")
        _, _, _, _, roster, _, _ = self.store.transact(NOW, adopt_species="cat")
        self.assertEqual(len(roster), 4)
        with self.assertRaises(ValueError):
            self.store.transact(NOW, adopt_species="dog")
        with self.assertRaises(ValueError):
            self.store.transact(NOW, adopt_species="random")
        egg_id = roster[1]["egg"]["id"]
        self.store.transact(NOW + 2 * HOUR, select_pet=egg_id, hatch_name="Miso")
        selected, _, _, _, roster, _, _ = self.store.transact(NOW + 2 * HOUR + 60, select_pet=pet.id)
        self.assertGreater(selected.hunger, pet.hunger)

    def test_themed_houses_unlock_adopt_empty_and_move_pet(self):
        pet, *_ = self.store.transact(NOW)
        pet.inventory["buttons"] = 30
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(pet.to_dict()),))
        # Unlock Pine Cabin (8 buttons) -> becomes empty active house
        subject, _, msg, _, roster, codex, houses = self.store.transact(NOW, unlock_house="cabin")
        self.assertIsNone(subject)
        self.assertIn("Pine Cabin", msg)
        self.assertEqual(houses["selected"], "cabin")
        self.assertIn("cabin", houses["unlocked"])
        empty_snap = snapshot(subject, [], NOW, msg, roster, codex, houses)
        self.assertEqual(empty_snap["kind"], "empty_house")
        self.assertEqual(empty_snap["house"]["id"], "cabin")
        # Adopt a Cat directly into the empty Pine Cabin using pooled household buttons!
        egg, _, _, _, roster, _, houses = self.store.transact(NOW, adopt_species="cat")
        self.assertIsInstance(egg, dict)
        self.assertEqual(egg["house_id"], "cabin")
        # Hatch Miso into Pine Cabin, then move Biscuit to Pine Cabin too!
        miso, _, _, _, _, _, _ = self.store.transact(NOW + 2 * HOUR, hatch_name="Miso")
        self.assertEqual(miso.house_id, "cabin")
        self.store.transact(NOW + 2 * HOUR, select_pet=pet.id)
        moved, history, msg, _, _, _, houses = self.store.transact(NOW + 2 * HOUR, move_pet_to="cabin")
        self.assertEqual(moved.house_id, "cabin")
        self.assertEqual(houses["selected"], "cabin")
        self.assertTrue(any(e["kind"] == "MOVED_HOUSE" for e in history))

    def test_version_one_save_upgrades_to_houses_schema_without_resetting_pet(self):
        legacy = Pet.create(NOW)
        path = Path(self.temp.name) / "legacy.sqlite3"
        with sqlite3.connect(path) as db:
            db.executescript("""
                CREATE TABLE pets (id TEXT PRIMARY KEY, state TEXT NOT NULL);
                CREATE TABLE events (id INTEGER PRIMARY KEY, pet_id TEXT NOT NULL, at REAL NOT NULL,
                    kind TEXT NOT NULL, message TEXT NOT NULL, need TEXT);
                PRAGMA user_version=1;
            """)
            db.execute("INSERT INTO pets(id,state) VALUES(?,?)", (legacy.id, json.dumps(legacy.to_dict())))
        store = Store(path)
        restored, _, _, _, roster, _, houses = store.transact(NOW)
        self.assertEqual(restored.id, legacy.id)
        self.assertEqual(restored.house_id, "cottage")
        self.assertEqual([member["kind"] for member in roster], ["pet"])
        self.assertEqual(houses["selected"], "cottage")
        with store.connect() as db:
            self.assertEqual(db.execute("PRAGMA user_version").fetchone()[0], 4)
            self.assertTrue(db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='houses'").fetchone())

    def test_harmony_breeding_inherits_genetics_and_builds_family_tree(self):
        biscuit, *_ = self.store.transact(NOW, name="Biscuit")
        biscuit.born_at -= 15 * 24 * HOUR
        biscuit.inventory["buttons"] = 20
        biscuit.affection = 80
        biscuit.preferences["treat_known"] = True
        biscuit.inventory["items"] = ["ball", "rope", "feather"]
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(biscuit.to_dict()),))
        # Adopt and hatch a second Beagle (Clover) in Sunny Cottage
        _, _, _, _, roster, _, _ = self.store.transact(NOW, adopt_species="dog")
        egg_id = roster[1]["egg"]["id"]
        clover, *_ = self.store.transact(NOW + 2 * HOUR, select_pet=egg_id, hatch_name="Clover")
        clover.born_at -= 15 * 24 * HOUR
        clover.affection = 80
        clover.preferences["treat_known"] = True
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=? WHERE id=?", (json.dumps(clover.to_dict()), clover.id))
        # Spending time & playing together builds Pair Bond and Harmony
        _, _, _, _, roster, codex, houses = self.store.transact(NOW + 8 * HOUR, action="play")
        breeding = houses["breeding"]
        self.assertTrue(breeding["eligible"])
        self.assertTrue(breeding["ready"])
        self.assertGreaterEqual(breeding["harmony"], 50)
        # Welcome a cozy nest (0 button cost!)
        _, history, msg, _, roster, codex, houses = self.store.transact(NOW + 8 * HOUR + 10, breed=True)
        self.assertIn("nest", msg)
        self.assertEqual(len(roster), 3)
        nest_egg = next(m["egg"] for m in roster if m["kind"] == "egg")
        # Hatch Gen 2 pup (Miso) and check genetics + Family Tree!
        miso, _, _, _, roster, codex, houses = self.store.transact(NOW + 10 * HOUR + 20, select_pet=nest_egg["id"], hatch_name="Miso")
        self.assertEqual(miso.species, "dog")
        self.assertEqual(miso.lineage["generation"], 2)
        self.assertEqual({p["name"] for p in miso.lineage["parents"]}, {"Biscuit", "Clover"})
        snap = snapshot(miso, [], NOW + 10 * HOUR + 20, roster=roster, codex=codex, houses_state=houses)
        self.assertEqual(snap["lineage"]["generation"], 2)
        self.assertEqual(snap["lineage"]["birth_house"], "Sunny Cottage")
        # Check parent's Family Tree lists Miso as offspring!
        parent_pet = next(m["pet"] for m in roster if m["kind"] == "pet" and m["pet"].id == biscuit.id)
        parent_snap = snapshot(parent_pet, [], NOW + 10 * HOUR + 20, roster=roster, codex=codex, houses_state=houses)
        self.assertEqual([c["name"] for c in parent_snap["lineage"]["children"]], ["Miso"])
        # Breeding cooldown prevents immediate repeat nest
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 10 * HOUR + 30, breed=True)

    def test_pair_bonds_are_independent_of_poll_frequency_and_clock_rollback(self):
        a = Pet.create(NOW, "A")
        b = Pet.create(NOW, "B")
        other = Store(Path(self.temp.name) / "other.sqlite3")
        for store in (self.store, other):
            with store.connect() as db:
                for pet in (a, b):
                    db.execute("INSERT INTO pets(id,state) VALUES(?,?)", (pet.id, json.dumps(pet.to_dict())))
        for seconds in range(5, 61, 5):
            self.store.transact(NOW + seconds)
        other.transact(NOW + 60)
        def bond(store):
            with store.connect() as db:
                state = json.loads(db.execute("SELECT state FROM pets WHERE id=?", (a.id,)).fetchone()[0])
                return state["pair_bonds"][b.id]
        self.assertAlmostEqual(bond(self.store), bond(other))
        self.store.transact(NOW + 30)
        self.store.transact(NOW + 60)
        self.assertAlmostEqual(bond(self.store), bond(other))

    def test_breeding_requires_two_adults(self):
        a = Pet.create(NOW, "A")
        b = Pet.create(NOW, "B")
        for pet in (a, b):
            pet.affection = 100
            pet.preferences["treat_known"] = True
        with self.store.connect() as db:
            for pet in (a, b):
                db.execute("INSERT INTO pets(id,state) VALUES(?,?)", (pet.id, json.dumps(pet.to_dict())))
        _, _, _, _, _, _, houses = self.store.transact(NOW + 60)
        self.assertFalse(houses["breeding"]["eligible"])
        self.assertIn("adult", houses["breeding"]["reason"])
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 60, breed=True)
        _, _, _, _, _, _, houses = self.store.transact(NOW + 14 * 24 * HOUR)
        self.assertTrue(houses["breeding"]["eligible"])

    def test_invalid_action_rolls_back(self):
        self.store.transact(NOW)
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 3600, action="unknown")
        p, _, _, _, _, _, _ = self.store.transact(NOW)
        self.assertEqual(p.updated_at, NOW)

    def test_invalid_room_is_not_rewritten(self):
        pet, *_ = self.store.transact(NOW)
        state = json.dumps(pet.to_dict() | {"room": {"version": 1, "style": "missing"}})
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (state,))
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 60, action="pet")
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT state FROM pets").fetchone()[0], state)

    def test_invalid_inventory_purchase_is_not_rewritten(self):
        pet, *_ = self.store.transact(NOW)
        state = json.dumps(pet.to_dict())
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 60, action="buy", item="missing")
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT state FROM pets").fetchone()[0], state)

    def test_legacy_inventory_upgrade_persists_only_after_success(self):
        pet, *_ = self.store.transact(NOW)
        legacy = pet.to_dict()
        del legacy["inventory"]
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(legacy),))
        with self.assertRaises(ValueError):
            self.store.transact(NOW + 60, action="buy", item="missing")
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute("SELECT state FROM pets").fetchone()[0]), legacy)
        upgraded, *_ = self.store.transact(NOW)
        self.assertEqual(upgraded.inventory, default_inventory())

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
        with self.store.connect() as db:
            db.execute("PRAGMA user_version=99")
        with self.assertRaises(ValueError):
            Store(self.path)

    def test_notification_claimed_once(self):
        p, *_ = self.store.transact(NOW)
        p.hunger = 65
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(p.to_dict()),))
        _, _, _, notice, _, _, _ = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNotNone(notice)
        _, _, _, duplicate, _, _, _ = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNone(duplicate)

    def test_answered_call_is_not_notified_later(self):
        p, *_ = self.store.transact(NOW)
        p.hunger = 70
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(p.to_dict()),))
        p, _, _, _, _, _, _ = self.store.transact(NOW + 60, action="feed")
        self.assertNotIn("hunger", p.calls)
        _, _, _, notice, _, _, _ = self.store.transact(NOW + 60, claim_notice=True)
        self.assertIsNone(notice)

    def test_offline_return_history_is_reverse_chronological(self):
        start = NOW + 10 * HOUR + 55 * 60
        self.store.transact(start)
        _, history, _, _, _, _, _ = self.store.transact(start + 10 * HOUR)
        timestamps = [event["at"] for event in history]
        self.assertEqual(timestamps, sorted(timestamps, reverse=True))
        self.assertEqual(history[0]["kind"], "RETURN")

    def test_mute_persists(self):
        self.store.transact(NOW, notifications=False)
        p, *_ = Store(self.path).transact(NOW)
        self.assertFalse(p.settings["notifications"])

    def test_first_run_onboarding_and_start_command(self):
        subject, _, _, _, roster, codex, houses = self.store.transact(NOW, allow_onboarding=True)
        self.assertIsNone(subject)
        self.assertEqual(roster, [])
        self.assertTrue(houses["onboarding"])
        snap = snapshot(subject, [], NOW, roster=roster, codex=codex, houses_state=houses)
        self.assertEqual(snap["kind"], "onboarding")
        # Start with chosen breed & name via CLI
        res = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "start", "pug", "Pudge"],
                             text=True, capture_output=True, check=True)
        started = json.loads(res.stdout)
        self.assertEqual(started["kind"], "pet")
        self.assertEqual((started["species"], started["name"]), ("pug", "Pudge"))
        self.assertEqual(started["appearance"]["version"], 2)
        # Rename via CLI
        res = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "name", "Mochi"],
                             text=True, capture_output=True, check=True)
        renamed = json.loads(res.stdout)
        self.assertEqual(renamed["name"], "Mochi")
        # Toggling roam while asleep gives a gentle hint
        self.store.transact(NOW + 10, action="sleep")
        _, _, msg, *_ = self.store.transact(NOW + 20, roaming=True)
        self.assertIn("as soon as they wake up", msg)

    def test_roam_toggle_persists_and_normalizes_legacy_settings(self):
        pet, *_ = self.store.transact(NOW)
        self.assertFalse(pet.settings["roaming"])
        # Legacy save without roaming key normalizes cleanly to False.
        legacy = pet.to_dict()
        legacy["settings"] = {"notifications": True, "mode": "cozy"}
        with self.store.connect() as db:
            db.execute("UPDATE pets SET state=?", (json.dumps(legacy),))
        restored, *_ = Store(self.path).transact(NOW)
        self.assertFalse(restored.settings["roaming"])
        # CLI roam on / toggle / off persist across transactions.
        res = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "roam", "on"],
                             text=True, capture_output=True, check=True)
        self.assertTrue(json.loads(res.stdout)["settings"]["roaming"])
        res = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "roam", "toggle"],
                             text=True, capture_output=True, check=True)
        self.assertFalse(json.loads(res.stdout)["settings"]["roaming"])
        res = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "--json", "roam", "toggle"],
                             text=True, capture_output=True, check=True)
        self.assertTrue(json.loads(res.stdout)["settings"]["roaming"])

    def test_backup_is_restorable_and_never_overwrites(self):
        original, *_ = self.store.transact(NOW, name="Crumb")
        backup = Path(self.temp.name) / "crumb.sqlite3"
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", ResourceWarning)
            self.assertEqual(self.store.backup(backup), backup)
            gc.collect()
        self.assertFalse([warning for warning in caught if issubclass(warning.category, ResourceWarning)])
        restored, history, *_ = Store(backup).transact(NOW)
        self.assertEqual(restored.id, original.id)
        self.assertTrue(any(event["kind"] == "BIRTH" for event in history))
        with self.assertRaises(FileExistsError):
            self.store.backup(backup)

    def test_backup_cli_reports_destination(self):
        self.store.transact(NOW)
        backup = Path(self.temp.name) / "pet-backup.sqlite3"
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path),
                                 "--json", "backup", str(backup)], text=True, capture_output=True,
                                check=True)
        self.assertEqual(json.loads(result.stdout)["backup"], str(backup))
        self.assertTrue(backup.is_file())

    def test_cli_history_includes_events_beyond_popup_limit(self):
        pet, *_ = self.store.transact(NOW)
        for minute in range(1, 22):
            self.store.transact(NOW + minute * 61, action="pet")
        self.assertGreater(len(self.store.history(pet.id)), 20)
        result = subprocess.run([Path(__file__).parent.parent / "omapet", "--db", str(self.path), "history"],
                                text=True, capture_output=True, check=True)
        self.assertGreater(len(result.stdout.splitlines()), 20)


class NotificationTests(unittest.TestCase):
    def test_send_uses_low_urgency_notification(self):
        with mock.patch("omapet.notifications.shutil.which", return_value="/usr/bin/notify-send"), \
             mock.patch("omapet.notifications.subprocess.run") as run:
            send("Biscuit brought you an imaginary ball.")
        run.assert_called_once_with(
            ["notify-send", "--app-name=Omapet", "--urgency=low", "--expire-time=8000",
             "--", "Omapet", "Biscuit brought you an imaginary ball."],
            timeout=3, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def test_send_failure_does_not_escape(self):
        with mock.patch("omapet.notifications.shutil.which", return_value="/usr/bin/notify-send"), \
             mock.patch("omapet.notifications.subprocess.run", side_effect=OSError):
            send("Biscuit brought you an imaginary ball.")


class InstallerTests(unittest.TestCase):
    def test_replace_preserves_old_plugin_on_validation_or_restart_failure(self):
        project = Path(__file__).parent.parent
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            bin_dir = home / "bin"
            bin_dir.mkdir()
            fake = bin_dir / "omarchy"
            fake.write_text("""#!/usr/bin/env bash
if [[ "$FAIL_AT" == validate && "$1 $2" == "plugin validate" ]]; then exit 1; fi
if [[ "$FAIL_AT" == restart && "$1 $2" == "restart shell" ]]; then exit 1; fi
""")
            fake.chmod(0o755)
            plugin = home / "config/omarchy/plugins/selessi.omapet"
            plugin.mkdir(parents=True)
            (plugin / "old-file").write_text("previous installation")
            env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / "config"),
                                "PATH": f"{bin_dir}:/usr/bin:/bin"}
            for failure in ("validate", "restart"):
                with self.subTest(failure=failure):
                    result = subprocess.run([project / "omapet-install", "install", "--replace"],
                                            env=env | {"FAIL_AT": failure}, text=True, capture_output=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual((plugin / "old-file").read_text(), "previous installation")
                    self.assertFalse(list(plugin.parent.glob(".selessi.omapet.stage.*")))

    def test_install_requires_omarchy_before_creating_files(self):
        project = Path(__file__).parent.parent
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / "config"),
                                "PATH": "/nonexistent"}
            result = subprocess.run(["/bin/bash", project / "omapet-install", "install"], env=env,
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 127)
            self.assertIn("requires the Omarchy", result.stderr)
            self.assertFalse((home / "config/omarchy/plugins/selessi.omapet").exists())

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
                    result = subprocess.run([project / "omapet-install", "install", "--db", database],
                                            env=env, text=True, capture_output=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("unsupported characters", result.stderr)
                    self.assertFalse((home / "config/omarchy/plugins/selessi.omapet").exists())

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
    rm -rf \"${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/plugins/selessi.omapet\"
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
            result = subprocess.run([project / "omapet-install", "install", "--db", str(database)],
                                    env=env, text=True, capture_output=True, check=True)
            self.assertIn("Installed selessi.omapet", result.stdout)
            plugin = home / "config/omarchy/plugins/selessi.omapet"
            self.assertTrue((plugin / "src/omapet/engine.py").is_file())
            self.assertTrue((plugin / "i18n/en.json").is_file())
            self.assertTrue((plugin / "desktop-context").is_file())
            self.assertTrue((plugin / "integrations/desktop_context.py").is_file())
            self.assertTrue((plugin / "RoamingPet.qml").is_file())
            self.assertTrue((plugin / "EggSprite.qml").is_file())
            self.assertTrue((plugin / "assets/Blob.js").is_file())
            self.assertTrue((plugin / "assets/Dog.js").is_file())
            self.assertTrue((plugin / "assets/Labrador.js").is_file())
            self.assertTrue((plugin / "assets/Golden.js").is_file())
            self.assertTrue((plugin / "assets/Poodle.js").is_file())
            self.assertTrue((plugin / "assets/Pug.js").is_file())
            self.assertTrue((plugin / "assets/Cat.js").is_file())
            self.assertTrue((plugin / "assets/Coat.js").is_file())
            self.assertTrue((plugin / "assets/Props.js").is_file())
            self.assertTrue((plugin / "assets/Room.js").is_file())
            self.assertTrue((plugin / "assets/Toys.js").is_file())
            self.assertFalse((plugin / "assets/Furniture.js").is_file())
            self.assertTrue((plugin / "src/omapet/appearance.py").is_file())
            self.assertFalse((plugin / "src/omapet/__pycache__").exists())
            self.assertNotIn(str(project), (plugin / "Service.qml").read_text())
            subprocess.run([plugin / "omapet", "--db", str(database), "status"], env=env,
                           stdout=subprocess.DEVNULL, check=True)
            self.assertTrue(database.is_file())
            self.assertTrue(list(shell_config.parent.glob("shell.json.omapet.bak.*")))
            unsafe = subprocess.run([project / "omapet-install", "install", "--replace", "--db", "bad|save.sqlite"],
                                    env=env, text=True, capture_output=True)
            self.assertEqual(unsafe.returncode, 2)
            self.assertTrue(plugin.is_dir())
            self.assertNotIn("plugin remove", commands.read_text())
            subprocess.run([project / "omapet-install", "install", "--replace", "--db", str(database)],
                           env=env, stdout=subprocess.DEVNULL, check=True)
            subprocess.run([project / "omapet-install", "uninstall"], env=env,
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
