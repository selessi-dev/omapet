"""Deterministic minute-step simulation; callers supply wall-clock time.

Hunger rises toward 100; all other needs are better when high. Offline sessions
are gentle and capped. Calls are episodes, so one ignored meal is one mistake.
"""
from datetime import datetime
from .model import SIGNATURE_TRICKS, SPECIES

HOUR = 3600
STEP = 60
OFFLINE_CAP = 8 * HOUR
ACTIONS = ("feed", "treat", "pet", "play", "fetch", "walk", "train", "clean", "medicine", "sleep", "wake")

PERSONALITY = {
    "curious": {
        "attention": "{name} brought you an imaginary ball.",
        "pet": "leans into your hand, then looks for the next interesting thing.",
        "play": "chases the ball under the desk and returns with a proud wiggle.",
        "fetch": "dashes after the imaginary ball and drops it at your feet.",
        "walk": "follows every interesting scent along the way.",
        "practice": "studies a suspicious pixel with great concentration.",
        "perform": "inspects the room with a very serious little nod.",
        "fetch_effect": (16, -8, 3, 3 * HOUR),
    },
    "cozy": {
        "attention": "{name} nudged a soft imaginary ball toward you.",
        "pet": "melts into your hand with a content little sigh.",
        "play": "rolls the ball closer, hoping you will stay a while.",
        "fetch": "pads after the imaginary ball and brings it back gently.",
        "walk": "stays close beside you for a quiet little loop.",
        "practice": "settles in close and practices a gentle cuddle pose.",
        "perform": "offers a warm little snuggle and waits happily.",
        "fetch_effect": (12, -6, 4, 5 * HOUR),
    },
    "bouncy": {
        "attention": "{name} launched an imaginary ball into the air.",
        "pet": "bounces in place and asks for another pat.",
        "play": "zooms after the ball and skids back with a grin.",
        "fetch": "rockets after the imaginary ball and races it back.",
        "walk": "sets off at a bouncy trot, ready to explore.",
        "practice": "springs up, trying to land a perfect tiny spin.",
        "perform": "spins in place with an extra bounce at the end.",
        "fetch_effect": (20, -12, 2, 2 * HOUR),
    },
}


def event(events, at, kind, message, need=None):
    events.append({"at": at, "kind": kind, "message": message, "need": need})


def clamp(p):
    for key in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"):
        setattr(p, key, max(20 if key == "health" else 0, min(100, getattr(p, key))))


def open_call(p, events, at, need, message, grace):
    if need not in p.calls:
        p.calls[need] = {"opened_at": at, "deadline": at + grace, "missed": False}
        event(events, at, "NEED_OPENED", message, need)


def answer(p, events, now, need):
    call = p.calls.pop(need, None)
    if call:
        event(events, now, "CARE_RECOVERY" if call["missed"] else "CARE_SUCCESS",
              f"{p.name}'s {need} call was answered.", need)


def resolve_satisfied_calls(p, events, now):
    conditions = {
        "hunger": p.hunger < 65,
        "cleanliness": p.cleanliness > 30,
        "health": p.health > 50,
    }
    for need, satisfied in conditions.items():
        if satisfied:
            answer(p, events, now, need)


def go_to_sleep(p, events, at):
    if p.sleeping:
        return
    p.sleeping = True
    event(events, at, "SLEEP", f"{p.name} curls up and falls asleep.")
    # Only once per dirty episode, even if sleep is toggled repeatedly.
    if p.cleanliness < 25 and not p.calls.get("cleanliness", {}).get("missed"):
        open_call(p, events, at, "cleanliness", f"{p.name} needs a wash.", HOUR)
        p.calls["cleanliness"]["missed"] = True
        event(events, at, "CARE_MISTAKE", f"{p.name} fell asleep dirty.", "cleanliness")


def advance(p, now):
    events = []
    if now <= p.updated_at:
        return events  # Clock rollback cannot age or rewind the save.
    gap = now - p.updated_at
    offline = gap > 300
    if offline:
        skipped = max(0, gap - OFFLINE_CAP)
        p.updated_at += skipped
        # Away time is not an attention deadline. Existing needs get fresh grace.
        for call in p.calls.values():
            call["deadline"] += gap
        p.next_attention += gap
    while p.updated_at + STEP <= now:
        at = p.updated_at + STEP
        night = datetime.fromtimestamp(at).hour >= 23 or datetime.fromtimestamp(at).hour < 7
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
        for key, rate in SPECIES[p.species]["rates"].items():
            if key == "energy" and p.sleeping:
                p.energy += 14 / 60
            else:
                sleep_factor = 0.35 if p.sleeping else 1
                setattr(p, key, getattr(p, key) + rate * factor * sleep_factor / 60)
        if p.hunger > 90 or p.cleanliness < 10:
            p.health -= factor * 2 / 60
        elif p.hunger < 65 and p.cleanliness > 40:
            p.health += 1 / 60
        clamp(p)
        resolve_satisfied_calls(p, events, at)
        if not offline:
            if p.hunger >= 65:
                open_call(p, events, at, "hunger", f"{p.name}'s tummy is rumbling.", HOUR)
            if p.cleanliness <= 30:
                open_call(p, events, at, "cleanliness", f"{p.name} could use a wash.", 2 * HOUR)
            if p.health <= 50:
                open_call(p, events, at, "health", f"{p.name} doesn't feel well.", 2 * HOUR)
            if at >= p.next_attention and not p.sleeping:
                open_call(p, events, at, "attention", PERSONALITY[p.personality]["attention"].format(name=p.name), 30 * 60)
            for need, call in list(p.calls.items()):
                # Sleep pauses attention, including calls already open at bedtime.
                if p.sleeping and need == "attention":
                    call["deadline"] += STEP
                elif at >= call["deadline"] and not call["missed"]:
                    call["missed"] = True
                    event(events, at, "CARE_MISTAKE", f"{p.name}'s {need} call went unanswered.", need)
        p.updated_at = at
    age_days = max(0, (now - p.born_at) / (24 * HOUR))
    stage = next(stage for days, stage in reversed(SPECIES[p.species]["stages"]) if age_days >= days)
    if stage != p.stage:
        p.stage = stage
        event(events, now, "GROWTH", f"{p.name} is now a {stage}.")
    if offline:
        event(events, now, "RETURN", f"{p.name} kept themself company while you were away.")
    return events


def act(p, action, now):
    if action not in ACTIONS:
        raise ValueError(f"Unknown action: {action}")
    events = []
    if now < p.cooldowns.get(action, 0):
        return events, f"{p.name} is still enjoying that. Give them a moment."
    if p.sleeping and action not in ("wake", "clean", "medicine", "sleep"):
        return events, f"{p.name} is asleep. Let them rest, or wake them first."
    messages = {
        "feed": "munches happily, then saves a crumb for later.",
        "treat": "holds the treat with both tiny paws.",
        "pet": PERSONALITY[p.personality]["pet"],
        "play": PERSONALITY[p.personality]["play"],
        "fetch": PERSONALITY[p.personality]["fetch"],
        "walk": PERSONALITY[p.personality]["walk"],
        "train": PERSONALITY[p.personality]["practice"],
        "clean": "shakes off the bubbles. Sparkling!",
        "medicine": "takes a little medicine and settles down.",
        "sleep": "gets tucked in for a long nap.",
        "wake": "stretches all the way to their toes.",
    }
    if action == "feed":
        if p.hunger < 15:
            return events, f"{p.name} sniffs the bowl. Still full!"
        p.hunger -= 35
        if p.hunger < 65:
            answer(p, events, now, "hunger")
    elif action == "treat":
        p.hunger -= 8
        p.happiness += 7
        p.affection += 1
    elif action == "pet":
        p.happiness += 6
        p.affection += 2
        answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
    elif action == "play":
        if p.energy < 15:
            return events, f"{p.name} yawns. A nap before another game?"
        p.happiness += 20
        p.energy -= 10
        p.hunger += 5
        p.cleanliness -= 4
        p.affection += 3
        answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
    elif action == "fetch":
        if p.energy < 15:
            return events, f"{p.name} yawns. A nap before another fetch?"
        happiness, energy, affection, attention_delay = PERSONALITY[p.personality]["fetch_effect"]
        p.happiness += happiness
        p.energy += energy
        p.affection += affection
        answer(p, events, now, "attention")
        p.next_attention = now + attention_delay
    elif action == "walk":
        if p.energy < 20:
            return events, f"{p.name} needs more energy before a walk."
        p.happiness += 14
        p.energy -= 8
        p.hunger += 4
        p.cleanliness -= 3
        p.affection += 3
        answer(p, events, now, "attention")
        p.next_attention = now + 4 * HOUR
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
            p.affection += 1
            if p.training == 3:
                p.trick = SIGNATURE_TRICKS[p.personality]
                event(events, now, "TRICK_LEARNED", f"{p.name} learned to {p.trick}!")
                messages["train"] = f"learned how to {p.trick}!"
            else:
                messages["train"] = f"practices carefully. {p.training}/3 sessions together."
    elif action == "clean":
        p.cleanliness = 100
        answer(p, events, now, "cleanliness")
    elif action == "medicine":
        if p.health > 70:
            return events, f"{p.name} feels fine. No medicine needed."
        p.health += 25
        if p.health > 50:
            answer(p, events, now, "health")
    elif action == "sleep":
        p.sleep_until = now + 8 * HOUR
        go_to_sleep(p, events, now)
    elif action == "wake":
        p.sleep_until = 0
        p.awake_until = now + 2 * HOUR
        p.sleeping = False
    clamp(p)
    resolve_satisfied_calls(p, events, now)
    p.cooldowns[action] = now + {"treat": 1800, "medicine": 4 * HOUR, "play": 120, "fetch": 180, "walk": 10 * 60, "train": 15 * 60, "pet": 60}.get(action, 10)
    p.reaction = {"feed": "eat", "treat": "eat", "pet": "happy", "play": "play", "fetch": "fetch", "walk": "walk", "train": "trick", "clean": "happy"}.get(action, "idle")
    p.reaction_until = now + 12
    message = f"{p.name} {messages[action]}"
    event(events, now, "ACTION", message, action)
    return events, message
