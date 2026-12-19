"""Deterministic minute-step cozy companion simulation; callers supply wall-clock time.

Gentle Rhythm rules:
- Pets stay healthy and comfortable on their own (zero sickness, zero care mistakes, zero punishment).
- Soft wishes (snack, brush/wash, play/company) invite bonding; answering them grants bonus Bond and
  cozy button finds, while ignoring them simply lets the wish fade peacefully as the pet self-cares.
"""
from datetime import datetime
import math
from .model import DAILY_BUTTON_LIMIT, FURNITURE, ROOM_STYLES, SIGNATURE_TRICKS, SPECIES, TOYS, TREATS


def _validate_now(now):
    if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(now) or now < 0:
        raise ValueError(f"Invalid timestamp: {now!r}")

HOUR = 3600
STEP = 60
OFFLINE_CAP = 8 * HOUR
ACTIONS = ("feed", "treat", "pet", "play", "fetch", "walk", "train", "room", "buy", "select", "place", "clean", "medicine", "sleep", "wake")

PERSONALITY = {
    "curious": {
        "attention": "{name} brought you a little toy, curious to play.",
        "pet": "leans into your hand, then looks for the next interesting thing.",
        "play": "chases the toy under the desk and returns with a proud wiggle.",
        "fetch": "dashes after the toy and drops it neatly at your feet.",
        "walk": "follows every interesting scent along the way.",
        "practice": "studies a suspicious pixel with great concentration.",
        "perform": "inspects the room with a very serious little nod.",
        "fetch_effect": (16, -8, 3, 3 * HOUR),
    },
    "cozy": {
        "attention": "{name} nudged a soft toy closer, hoping to hang out.",
        "pet": "melts into your hand with a content little sigh.",
        "play": "rolls the toy closer, hoping you will stay a while.",
        "fetch": "pads after the toy and brings it back gently.",
        "walk": "stays close beside you for a quiet little loop.",
        "practice": "settles in close and practices a gentle cuddle pose.",
        "perform": "offers a warm little snuggle and waits happily.",
        "fetch_effect": (12, -6, 4, 5 * HOUR),
    },
    "bouncy": {
        "attention": "{name} bounced by the toy basket, eager for a game!",
        "pet": "bounces in place and asks for another pat.",
        "play": "zooms after the toy and skids back with a grin.",
        "fetch": "rockets after the toy and races it back.",
        "walk": "sets off at a bouncy trot, ready to explore.",
        "practice": "springs up, trying to land a perfect tiny spin.",
        "perform": "spins in place with an extra bounce at the end.",
        "fetch_effect": (20, -12, 2, 2 * HOUR),
    },
}


def event(events, at, kind, message, need=None):
    events.append({"at": at, "kind": kind, "message": message, "need": need})


def clamp(p):
    for key in ("hunger", "happiness", "energy", "cleanliness", "affection"):
        setattr(p, key, max(0, min(100, getattr(p, key))))
    # Gentle Rhythm: pets always remain healthy and never suffer health decay.
    p.health = 100


def award_daily_button(p, events, now):
    day = datetime.fromtimestamp(now).date().isoformat()
    if p.inventory["last_button_day"] != day:
        p.inventory["last_button_day"] = day
        p.inventory["daily_buttons"] = 0
    if p.inventory["daily_buttons"] < DAILY_BUTTON_LIMIT and p.inventory["buttons"] < 99:
        p.inventory["buttons"] += 1
        p.inventory["daily_buttons"] += 1
        event(events, now, "BUTTON_FOUND", f"{p.name} found a bright little button!", "inventory")
        return True
    return False


def open_call(p, events, at, need, message, grace):
    if need not in p.calls:
        p.calls[need] = {"opened_at": at, "deadline": at + grace, "missed": False}
        event(events, at, "NEED_OPENED", message, need)


def answer(p, events, now, need):
    call = p.calls.pop(need, None)
    if call:
        # Answering a gentle wish builds warm extra Bond and can find a button.
        p.affection = min(100, p.affection + 2)
        event(events, now, "CARE_SUCCESS", f"{p.name}'s {need} wish was granted.", need)
        return True
    return False


def resolve_satisfied_calls(p, events, now):
    conditions = {
        "hunger": p.hunger < 65,
        "cleanliness": p.cleanliness > 35,
        "health": True,  # Legacy health calls always clear cleanly under Gentle Rhythm.
    }
    for need, satisfied in conditions.items():
        if satisfied:
            answer(p, events, now, need)


def go_to_sleep(p, events, at):
    if p.sleeping:
        return
    p.sleeping = True
    p.walk_until = 0
    event(events, at, "SLEEP", f"{p.name} curls up and falls asleep.")


def advance(p, now):
    _validate_now(now)
    if p.species not in SPECIES:
        raise ValueError(f"Unknown species: {p.species}")
    if p.personality not in PERSONALITY:
        raise ValueError(f"Unknown personality: {p.personality}")
    events = []
    if now <= p.updated_at:
        return events  # Clock rollback cannot age or rewind the save.
    gap = now - p.updated_at
    offline = gap > 300
    if offline:
        skipped = max(0, gap - OFFLINE_CAP)
        p.updated_at += skipped
        # Away time is never stressful: existing wishes get fresh grace.
        for call in p.calls.values():
            call["deadline"] += gap
        p.next_attention += gap
    rates = SPECIES[p.species]["rates"]
    # Hoist per-minute work out of clamp()/resolve_satisfied_calls() calls;
    # semantics (floors, clamping, call-clearing order) are unchanged.
    while p.updated_at + STEP <= now:
        at = p.updated_at + STEP
        hour = datetime.fromtimestamp(at).hour
        night = hour >= 23 or hour < 7
        should_sleep = at < p.sleep_until or (night and at >= p.awake_until) or p.energy < 8
        if should_sleep and not p.sleeping:
            if offline:
                p.sleeping = True
            else:
                go_to_sleep(p, events, at)
        elif p.sleeping and not should_sleep and p.energy >= 75:
            p.sleeping = False
            event(events, at, "WAKE", f"{p.name} stretches and peeks out.")
        factor = 0.25 if offline else 1.0
        sleep_factor = 0.35 if p.sleeping else 1
        if p.sleeping:
            p.energy += 14 / 60
        else:
            p.energy += rates["energy"] * factor * sleep_factor / 60
        # affection never decays (gentle floor protects earned friendship).
        p.hunger += rates["hunger"] * factor * sleep_factor / 60
        p.happiness += rates["happiness"] * factor * sleep_factor / 60
        p.cleanliness += rates["cleanliness"] * factor * sleep_factor / 60
        # Keep baseline comfort gentle (no starvation or misery floors)
        p.hunger = max(0, min(80, p.hunger))
        p.happiness = max(40, min(100, p.happiness))
        p.cleanliness = max(25, min(100, p.cleanliness))
        p.energy = max(0, min(100, p.energy))
        p.affection = max(0, min(100, p.affection))
        p.health = 100
        # resolve_satisfied_calls, inlined: hunger < 65, cleanliness > 35, health always.
        if p.hunger < 65:
            answer(p, events, at, "hunger")
        if p.cleanliness > 35:
            answer(p, events, at, "cleanliness")
        answer(p, events, at, "health")
        if not offline:
            if p.hunger >= 65:
                open_call(p, events, at, "hunger", f"{p.name} would love a tasty snack.", 2 * HOUR)
            if p.cleanliness <= 35:
                open_call(p, events, at, "cleanliness", f"{p.name} is ready for a cozy brush.", 2 * HOUR)
            if at >= p.next_attention and not p.sleeping:
                open_call(p, events, at, "attention", PERSONALITY[p.personality]["attention"].format(name=p.name), 45 * 60)
            for need, call in list(p.calls.items()):
                # Sleep pauses play/company wishes.
                if p.sleeping and need == "attention":
                    call["deadline"] += STEP
                elif at >= call["deadline"]:
                    # Gentle Rhythm: unanswered wishes fade peacefully with zero penalties!
                    p.calls.pop(need, None)
                    if need == "hunger":
                        p.hunger = min(p.hunger, 48)
                    elif need == "cleanliness":
                        p.cleanliness = max(p.cleanliness, 55)
                    elif need == "attention":
                        p.next_attention = at + 4 * HOUR
        p.updated_at = at
    age_days = max(0, (now - p.born_at) / (24 * HOUR))
    stage = next(stage for days, stage in reversed(SPECIES[p.species]["stages"]) if age_days >= days)
    if stage != p.stage:
        p.stage = stage
        event(events, now, "GROWTH", f"{p.name} is now a {stage}.")
    if offline:
        event(events, now, "RETURN", f"{p.name} kept cozy while you were away.")
    return events


def check_favorite_toy(p, events, now):
    toy = p.inventory["selected"]
    if toy != p.preferences["favorite_toy"]:
        return ""
    p.happiness += 4
    p.affection += 2
    if not p.preferences["toy_known"]:
        p.preferences["toy_known"] = True
        label = TOYS[toy]["label"].lower()
        event(events, now, "FAVORITE_FOUND", f"{p.name} adores the {label}! Favorite toy discovered!", "preferences")
        return f" Favorite toy discovered: {TOYS[toy]['label']}!"
    return " Their eyes light up for their favorite toy!"


def act(p, action, now, item=None):
    _validate_now(now)
    if action not in ACTIONS:
        raise ValueError(f"Unknown action: {action}")
    events = []
    if now < p.cooldowns.get(action, 0):
        remaining = max(1, int(p.cooldowns[action] - now))
        if remaining >= 60:
            mins = (remaining + 59) // 60
            unit = "min" if mins == 1 else "mins"
            return events, f"{p.name} is still savoring that — ready in {mins} {unit}."
        return events, f"{p.name} is still enjoying that — ready in {remaining}s."
    if p.sleeping and action not in ("wake", "clean", "medicine", "room", "buy", "select", "place", "sleep"):
        return events, f"{p.name} is asleep. Let them rest, or wake them first."
    messages = {
        "feed": "munches happily, then saves a crumb for later.",
        "treat": "nibbles the treat happily.",
        "pet": PERSONALITY[p.personality]["pet"],
        "play": PERSONALITY[p.personality]["play"],
        "fetch": PERSONALITY[p.personality]["fetch"],
        "walk": PERSONALITY[p.personality]["walk"],
        "train": PERSONALITY[p.personality]["practice"],
        "room": "looks around their newly arranged room.",
        "buy": "adds a new toy to their basket.",
        "select": "chooses a favorite toy for now.",
        "place": "arranges the room just so.",
        "clean": "shakes out a fluffy coat after a cozy brush!",
        "medicine": "is already cozy and healthy—no medicine needed!",
        "sleep": "gets tucked in for a long nap.",
        "wake": "stretches all the way to their toes.",
    }
    wish_answered = False
    if action == "feed":
        if p.hunger < 15:
            return events, f"{p.name} sniffs the bowl. Still full!"
        p.hunger -= 35
        p.affection += 1
        if p.hunger < 65:
            wish_answered = answer(p, events, now, "hunger")
    elif action == "treat":
        snack = item or "biscuit"
        if snack not in TREATS:
            raise ValueError(f"Unknown treat: {snack}")
        label = TREATS[snack]["label"]
        p.hunger -= 12
        p.happiness += 10
        p.affection += 3
        if snack == p.preferences["favorite_treat"]:
            p.happiness += 8
            p.affection += 4
            if not p.preferences["treat_known"]:
                p.preferences["treat_known"] = True
                event(events, now, "FAVORITE_FOUND", f"{p.name} adores {label}s! Favorite treat discovered!", "preferences")
                messages["treat"] = f"adores the {label}! Favorite treat discovered!"
            else:
                messages["treat"] = f"wags wildly for their favorite {label.lower()}!"
        else:
            messages["treat"] = f"happily munches the {label.lower()}."
        if p.hunger < 65:
            wish_answered = answer(p, events, now, "hunger")
    elif action == "pet":
        p.happiness += 8
        p.affection += 2
        wish_answered = answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
    elif action == "play":
        if p.energy < 15:
            return events, f"{p.name} yawns. A nap before another game?"
        p.happiness += 20
        p.energy -= 10
        p.hunger += 5
        p.cleanliness -= 3
        p.affection += 3
        messages["play"] += f" Their {TOYS[p.inventory['selected']]['label'].lower()} comes along."
        messages["play"] += check_favorite_toy(p, events, now)
        wish_answered = answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
    elif action == "fetch":
        if p.energy < 15:
            return events, f"{p.name} yawns. A nap before another fetch?"
        happiness, energy, affection, attention_delay = PERSONALITY[p.personality]["fetch_effect"]
        p.happiness += happiness
        p.energy += energy
        p.affection += affection
        messages["fetch"] += f" Their {TOYS[p.inventory['selected']]['label'].lower()} comes along."
        messages["fetch"] += check_favorite_toy(p, events, now)
        wish_answered = answer(p, events, now, "attention")
        p.next_attention = now + attention_delay
    elif action == "walk":
        if p.energy < 20:
            return events, f"{p.name} needs more energy before a walk."
        p.walk_until = now + 5 * 60
        if "attention" not in p.calls:
            return events, f"{p.name} sets off on a cozy desktop stroll."
        p.happiness += 14
        p.energy -= 8
        p.hunger += 4
        p.cleanliness -= 3
        p.affection += 3
        wish_answered = answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
    elif action == "room":
        current = ROOM_STYLES.index(p.room["style"])
        style = ROOM_STYLES[(current + 1) % len(ROOM_STYLES)]
        p.room["style"] = style
        messages["room"] = f"settles into the {style} room."
    elif action == "buy":
        catalog = TOYS if item in TOYS else FURNITURE if item in FURNITURE else None
        if catalog is None:
            raise ValueError(f"Unknown shop item: {item}")
        owned = p.inventory["items"] if catalog is TOYS else p.room["furniture"]
        if item in owned:
            return events, f"{p.name} already has that {catalog[item]['label'].lower()}."
        price = catalog[item]["price"]
        if p.inventory["buttons"] < price:
            return events, f"{p.name} needs {price} buttons for the {catalog[item]['label'].lower()}."
        p.inventory["buttons"] -= price
        if catalog is TOYS:
            p.inventory["items"].append(item)
            p.inventory["selected"] = item
            event(events, now, "TOY_ADDED", f"{p.name} brought home a {catalog[item]['label'].lower()}.", "inventory")
            messages["buy"] = f"brings home a {catalog[item]['label'].lower()}."
        else:
            p.room["furniture"].append(item)
            p.room["placed"].append(item)
            event(events, now, "FURNITURE_ADDED", f"{p.name} arranged a {catalog[item]['label'].lower()} in the room.", "room")
            messages["buy"] = f"brings home a {catalog[item]['label'].lower()} for the room."
    elif action == "select":
        if item not in TOYS:
            raise ValueError(f"Unknown toy: {item}")
        if item not in p.inventory["items"]:
            return events, f"{p.name} does not have that {TOYS[item]['label'].lower()} yet."
        p.inventory["selected"] = item
        messages["select"] = f"chooses the {TOYS[item]['label'].lower()} for now."
    elif action == "place":
        if item not in FURNITURE:
            raise ValueError(f"Unknown furniture: {item}")
        if item not in p.room["furniture"]:
            return events, f"{p.name} does not have that {FURNITURE[item]['label'].lower()} yet."
        if item in p.room["placed"]:
            p.room["placed"].remove(item)
            messages["place"] = f"puts the {FURNITURE[item]['label'].lower()} away for now."
        else:
            p.room["placed"].append(item)
            messages["place"] = f"sets out the {FURNITURE[item]['label'].lower()}."
    elif action == "train":
        if p.energy < 20:
            return events, f"{p.name} needs more energy before practicing a trick."
        if p.trick:
            p.happiness += 6
            p.energy -= 3
            p.affection += 2
            messages["train"] = PERSONALITY[p.personality]["perform"]
        else:
            p.training += 1
            p.happiness += 4
            p.energy -= 6
            p.affection += 2
            if p.training == 3:
                p.trick = SIGNATURE_TRICKS[p.personality]
                event(events, now, "TRICK_LEARNED", f"{p.name} learned to {p.trick}!")
                messages["train"] = f"learned how to {p.trick}!"
            else:
                messages["train"] = f"practices carefully. {p.training}/3 sessions together."
    elif action == "clean":
        p.cleanliness = 100
        p.happiness += 5
        p.affection += 2
        wish_answered = answer(p, events, now, "cleanliness")
    elif action == "medicine":
        return events, f"{p.name} {messages['medicine']}"
    elif action == "sleep":
        p.sleep_until = now + 8 * HOUR
        go_to_sleep(p, events, now)
    elif action == "wake":
        p.sleep_until = 0
        p.awake_until = now + 2 * HOUR
        p.sleeping = False

    if wish_answered and award_daily_button(p, events, now):
        messages[action] += " A bright little button turned up too!"

    clamp(p)
    resolve_satisfied_calls(p, events, now)
    p.cooldowns[action] = now + {
        "treat": 5 * 60, "play": 90, "fetch": 120, "walk": 5 * 60,
        "train": 10 * 60, "pet": 30, "room": 0, "buy": 0, "select": 0, "place": 0,
    }.get(action, 10)
    p.reaction = {"feed": "eat", "treat": "eat", "pet": "happy", "play": "play", "fetch": "fetch", "walk": "walk", "train": "trick", "clean": "happy"}.get(action, "idle")
    p.reaction_until = now + 12
    message = f"{p.name} {messages[action]}"
    event(events, now, "ACTION", message, action)
    return events, message


BREEDING_HARMONY_THRESHOLD = 50
BREEDING_COOLDOWN = 24 * HOUR


def advance_house_bonds(pets, elapsed_seconds):
    """Pets sharing a house gently build Pair Bond over time."""
    if elapsed_seconds <= 0:
        return
    hours = min(8.0, elapsed_seconds / HOUR)
    gain = hours * 2.5
    if gain <= 0:
        return
    for i, a in enumerate(pets):
        for b in pets[i + 1:]:
            if a.house_id == b.house_id:
                a.pair_bonds[b.id] = min(100.0, a.pair_bonds.get(b.id, 0.0) + gain)
                b.pair_bonds[a.id] = min(100.0, b.pair_bonds.get(a.id, 0.0) + gain)


def boost_house_pair_bonds(pets, active_pet, amount=4.0):
    """Cozy care, play, and favorite treats gently lift Pair Bond with housemates."""
    if active_pet is None:
        return
    for other in pets:
        if other.id != active_pet.id and other.house_id == active_pet.house_id:
            active_pet.pair_bonds[other.id] = min(100.0, active_pet.pair_bonds.get(other.id, 0.0) + amount)
            other.pair_bonds[active_pet.id] = min(100.0, other.pair_bonds.get(active_pet.id, 0.0) + amount)


def pair_harmony(a, b):
    """Compute transparent Harmony score (0-100) and human-readable contributing factors."""
    factors = []
    # 1. Owner Bond (0..30)
    avg_bond = (a.affection + b.affection) / 2.0
    bond_pts = min(30.0, avg_bond * 0.35)
    if avg_bond >= 40:
        factors.append("Strong owner bond")

    # 2. Pair Bond (0..25)
    pb = (a.pair_bonds.get(b.id, 0.0) + b.pair_bonds.get(a.id, 0.0)) / 2.0
    pair_pts = min(25.0, pb * 0.35)
    if pb >= 25:
        factors.append("Close housemates")

    # 3. Personality compatibility (10..15)
    if a.personality != b.personality:
        pers_pts = 15.0
        factors.append("Great personality match")
    else:
        pers_pts = 10.0
        factors.append("Kindred spirits")

    # 4. Discovered Favorites (0..15)
    fav_count = sum(1 for p in (a, b) for k in ("treat_known", "toy_known") if p.preferences.get(k))
    fav_pts = min(15.0, fav_count * 5.0)
    if fav_count > 0:
        factors.append("Favorites discovered")

    # 5. Cozy Room Furniture (0..15)
    placed = set(a.room.get("placed", [])) | set(b.room.get("placed", []))
    room_pts = min(15.0, len(placed) * 5.0)
    if placed:
        factors.append("Cozy room decor")

    score = int(round(min(100.0, bond_pts + pair_pts + pers_pts + fav_pts + room_pts)))
    return score, factors


def best_breeding_pair(pets, house_id, house_member_count, max_house_size, now):
    """Find the highest-harmony same-species pair in a house and report readiness."""
    house_pets = [p for p in pets if p.house_id == house_id]
    candidates = []
    for i, a in enumerate(house_pets):
        for b in house_pets[i + 1:]:
            if a.species != b.species or a.stage != "adult" or b.stage != "adult":
                continue
            score, factors = pair_harmony(a, b)
            on_cooldown = now < a.breed_cooldown_until or now < b.breed_cooldown_until
            candidates.append((score, on_cooldown, a, b, factors))
    if not candidates:
        return {
            "eligible": False, "ready": False, "harmony": 0, "pair": [], "species": "",
            "factors": [], "reason": "Share a house with two adult pets of the same breed to build Harmony.",
        }
    candidates.sort(key=lambda item: (item[1], -item[0]))
    score, on_cooldown, a, b, factors = candidates[0]
    pair_info = [{"id": a.id, "name": a.name}, {"id": b.id, "name": b.name}]
    if house_member_count >= max_house_size:
        reason = f"House is full ({house_member_count}/{max_house_size})."
        ready = False
    elif on_cooldown:
        reason = f"{a.name} & {b.name} are resting after their recent nest."
        ready = False
    elif score < BREEDING_HARMONY_THRESHOLD:
        reason = f"Build a bit more Bond, treats, or room decor ({score}% / {BREEDING_HARMONY_THRESHOLD}% Harmony)."
        ready = False
    else:
        reason = ""
        ready = True
    return {
        "eligible": True, "ready": ready, "harmony": score, "pair": pair_info,
        "species": a.species, "factors": factors, "reason": reason,
    }
