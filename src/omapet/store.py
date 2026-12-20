"""SQLite unit of work. Every command advances + acts + saves in one transaction."""
from contextlib import closing, contextmanager
import json
import os
from pathlib import Path
import sqlite3
import math
import tempfile
import uuid
from .appearance import inherit_appearance
from .engine import BREEDING_COOLDOWN, act, advance, advance_house_bonds, best_breeding_pair, boost_house_pair_bonds
from .model import HOUSES, MAX_HOUSE_SIZE, Pet, SPECIES, TOYS

MAX_ROSTER = MAX_HOUSE_SIZE
SPECIES_EGG_COST = 10
RANDOM_EGG_COST = 6


def default_path():
    return Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state")) / "omapet/pet.sqlite3"


def _spend_buttons(pets, preferred_pet, price):
    """Spend buttons from preferred_pet first, then pool across other pets if needed."""
    ordered = ([preferred_pet] if preferred_pet else []) + [p for p in pets if p is not preferred_pet]
    total = sum(p.inventory["buttons"] for p in ordered)
    if total < price:
        return False
    remaining = price
    for pet in ordered:
        take = min(pet.inventory["buttons"], remaining)
        pet.inventory["buttons"] -= take
        remaining -= take
        if remaining == 0:
            break
    return True


class Store:
    def __init__(self, path=None):
        self.path = Path(path) if path else default_path()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version not in (0, 1, 2, 3, 4):
                raise ValueError(f"Save schema {version} is newer than this program supports")
            db.executescript("""
                BEGIN IMMEDIATE;
                CREATE TABLE IF NOT EXISTS pets (id TEXT PRIMARY KEY, state TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY, pet_id TEXT NOT NULL, at REAL NOT NULL,
                    kind TEXT NOT NULL, message TEXT NOT NULL, need TEXT,
                    bond REAL NOT NULL DEFAULT 0);
                CREATE INDEX IF NOT EXISTS events_pet_time ON events(pet_id, at);
                CREATE TABLE IF NOT EXISTS app_state (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS eggs (
                    id TEXT PRIMARY KEY, species TEXT NOT NULL, bought_at REAL NOT NULL,
                    hatch_at REAL NOT NULL, hatched_at REAL, notified_at REAL,
                    house_id TEXT NOT NULL DEFAULT 'cottage',
                    parents TEXT NOT NULL DEFAULT '[]',
                    harmony REAL NOT NULL DEFAULT 0.5
                );
                CREATE TABLE IF NOT EXISTS houses (
                    id TEXT PRIMARY KEY, name TEXT NOT NULL, theme TEXT NOT NULL, unlocked_at REAL NOT NULL
                );
            """)
            egg_cols = {row["name"] for row in db.execute("PRAGMA table_info(eggs)")}
            if "house_id" not in egg_cols:
                db.execute("ALTER TABLE eggs ADD COLUMN house_id TEXT NOT NULL DEFAULT 'cottage'")
            if "parents" not in egg_cols:
                db.execute("ALTER TABLE eggs ADD COLUMN parents TEXT NOT NULL DEFAULT '[]'")
            if "harmony" not in egg_cols:
                db.execute("ALTER TABLE eggs ADD COLUMN harmony REAL NOT NULL DEFAULT 0.5")
            event_cols = {row["name"] for row in db.execute("PRAGMA table_info(events)")}
            if "bond" not in event_cols:
                db.execute("ALTER TABLE events ADD COLUMN bond REAL NOT NULL DEFAULT 0")
            db.execute(
                "INSERT OR IGNORE INTO houses(id, name, theme, unlocked_at) VALUES('cottage', 'Sunny Cottage', 'cottage', 0)"
            )
            db.execute("PRAGMA user_version=4")

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def transact(self, now, action=None, item=None, name=None, notifications=None, roaming=None,
                 roam_family=None, claim_notice=False, select_pet=None, adopt_species=None,
                 hatch_name=None, check_in=False, select_house=None, unlock_house=None,
                 move_pet_to=None, breed=False, allow_onboarding=False, start_pet=None):
        if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(now) or now < 0:
            raise ValueError(f"Invalid timestamp: {now!r}")
        notice = None
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            pets = []
            for row in db.execute("SELECT id,state FROM pets ORDER BY rowid"):
                try:
                    pets.append(Pet(**json.loads(row["state"])))
                except (json.JSONDecodeError, TypeError, ValueError) as exc:
                    raise ValueError(f"Corrupt saved pet state: {exc}") from exc
            eggs = [dict(row) for row in db.execute("SELECT * FROM eggs ORDER BY rowid")]
            for egg in eggs:
                egg.setdefault("house_id", "cottage")
                egg.setdefault("parents", "[]")
                egg.setdefault("harmony", 0.5)
                if egg["species"] not in SPECIES:
                    raise ValueError(f"Unknown egg species: {egg['species']}")
                if egg["house_id"] not in HOUSES:
                    raise ValueError(f"Unknown egg house: {egg['house_id']}")
                try:
                    harmony = float(egg["harmony"])
                    if not math.isfinite(harmony) or not 0 <= harmony <= 1:
                        raise ValueError("Invalid egg harmony")
                    egg["harmony"] = harmony
                    parents = json.loads(egg.get("parents") or "[]")
                    if not isinstance(parents, list) or len(parents) > 2 or any(
                        not isinstance(e, dict) or not isinstance(e.get("id"), str) or not isinstance(e.get("name"), str)
                        for e in parents):
                        raise ValueError("Invalid egg parents")
                    egg["parents"] = parents
                except (json.JSONDecodeError, TypeError, ValueError) as exc:
                    raise ValueError(f"Corrupt saved egg state: {exc}") from exc
            unlocked_rows = [dict(row) for row in db.execute("SELECT * FROM houses ORDER BY rowid")]
            unlocked_ids = {row["id"] for row in unlocked_rows}
            if "cottage" not in unlocked_ids:
                db.execute("INSERT OR IGNORE INTO houses(id,name,theme,unlocked_at) VALUES('cottage','Sunny Cottage','cottage',?)", (now,))
                unlocked_ids.add("cottage")

            prev_updated = min((p.updated_at for p in pets), default=now)
            bond_row = db.execute("SELECT value FROM app_state WHERE key='bonds_updated_at'").fetchone()
            bond_updated = float(bond_row["value"]) if bond_row else prev_updated
            events = {pet.id: advance(pet, now) for pet in pets}
            advance_house_bonds(pets, max(0.0, now - bond_updated))
            db.execute("INSERT INTO app_state(key,value) VALUES('bonds_updated_at',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                       (str(max(now, bond_updated)),))

            if start_pet is not None:
                start_species, start_name = start_pet
                if pets or eggs:
                    raise ValueError("Your home already has a pet.")
                if start_species not in SPECIES or not SPECIES[start_species].get("adoptable"):
                    raise ValueError("That species is not ready for adoption yet.")
                pet = Pet.create(now, start_name or "Biscuit", species=start_species, house_id="cottage")
                pets.append(pet)
                events[pet.id] = [{"at": now, "kind": "BIRTH", "message": f"{pet.name} arrives home! Hello, world!", "need": None}]
            elif not pets and not eggs:
                if allow_onboarding:
                    houses_state = {
                        "selected": "cottage",
                        "unlocked": sorted(unlocked_ids),
                        "total_buttons": 0,
                        "onboarding": True,
                        "breeding": best_breeding_pair([], "cottage", 0, MAX_HOUSE_SIZE, now),
                    }
                    codex = {"species": [], "coats": [], "patterns": [], "rarities": []}
                    return None, [], None, None, [], codex, houses_state
                pet = Pet.create(now, name or "Biscuit", house_id="cottage")
                pets.append(pet)
                events[pet.id] = [{"at": now, "kind": "BIRTH", "message": f"{pet.name} peeks out. Hello, world!", "need": None}]

            for egg in eggs:
                if egg["hatched_at"] is None and now >= egg["hatch_at"]:
                    egg["hatched_at"] = egg["hatch_at"]

            pet_by_id = {pet.id: pet for pet in pets}
            egg_by_id = {egg["id"]: egg for egg in eggs}
            roster_ids = [pet.id for pet in pets] + [egg["id"] for egg in eggs]

            house_row = db.execute("SELECT value FROM app_state WHERE key='selected_house_id'").fetchone()
            selected_house_id = house_row["value"] if house_row and house_row["value"] in unlocked_ids else "cottage"

            selected_row = db.execute("SELECT value FROM app_state WHERE key='selected_pet_id'").fetchone()
            selected_id = selected_row["value"] if selected_row and selected_row["value"] in roster_ids else (roster_ids[0] if roster_ids else "")

            message = None

            # Unlock a new themed house
            if unlock_house is not None:
                if unlock_house not in HOUSES:
                    raise ValueError(f"Unknown house: {unlock_house}")
                if unlock_house in unlocked_ids:
                    raise ValueError(f"{HOUSES[unlock_house]['label']} is already unlocked.")
                price = HOUSES[unlock_house]["price"]
                pref_pet = pet_by_id.get(selected_id)
                if not _spend_buttons(pets, pref_pet, price):
                    raise ValueError(f"You need {price} buttons to unlock {HOUSES[unlock_house]['label']}.")
                info = HOUSES[unlock_house]
                db.execute("INSERT INTO houses(id,name,theme,unlocked_at) VALUES(?,?,?,?)",
                           (unlock_house, info["label"], info["theme"], now))
                unlocked_ids.add(unlock_house)
                selected_house_id = unlock_house
                selected_id = ""
                message = f"Unlocked {info['label']}! Ready to welcome new friends."

            # Switch active house
            if select_house is not None:
                if select_house not in unlocked_ids:
                    raise ValueError(f"House is not unlocked: {select_house}")
                selected_house_id = select_house
                house_members = [p.id for p in pets if p.house_id == selected_house_id] + [
                    e["id"] for e in eggs if e["house_id"] == selected_house_id]
                if selected_id not in house_members:
                    selected_id = house_members[0] if house_members else ""

            # Switch active roster member (also switches to their house)
            if select_pet is not None:
                if select_pet not in roster_ids:
                    raise ValueError("Unknown roster member")
                selected_id = select_pet
                member = pet_by_id.get(selected_id) or egg_by_id.get(selected_id)
                selected_house_id = member.house_id if isinstance(member, Pet) else member["house_id"]

            if check_in:
                hatched = next((egg for egg in eggs if egg["hatched_at"] is not None), None)
                if hatched:
                    selected_id = hatched["id"]
                    selected_house_id = hatched["house_id"]

            # Keep selected_id aligned with selected_house_id (unless empty house)
            house_member_ids = [p.id for p in pets if p.house_id == selected_house_id] + [
                e["id"] for e in eggs if e["house_id"] == selected_house_id]
            if selected_id and selected_id not in house_member_ids:
                selected_id = house_member_ids[0] if house_member_ids else ""
            elif not selected_id and house_member_ids:
                selected_id = house_member_ids[0]

            selected_pet = pet_by_id.get(selected_id)
            selected_egg = egg_by_id.get(selected_id)

            if move_pet_to is not None:
                if selected_pet is None:
                    raise ValueError("Select a hatched pet before moving houses")
                if move_pet_to not in unlocked_ids:
                    raise ValueError(f"House is not unlocked: {move_pet_to}")
                if selected_pet.house_id == move_pet_to:
                    message = f"{selected_pet.name} already lives in {HOUSES[move_pet_to]['label']}."
                else:
                    target_count = sum(1 for p in pets if p.house_id == move_pet_to) + sum(1 for e in eggs if e["house_id"] == move_pet_to)
                    if target_count >= MAX_HOUSE_SIZE:
                        raise ValueError(f"{HOUSES[move_pet_to]['label']} already has room for {MAX_HOUSE_SIZE} pets and eggs.")
                    selected_pet.house_id = move_pet_to
                    selected_house_id = move_pet_to
                    events[selected_pet.id].append({
                        "at": now, "kind": "MOVED_HOUSE",
                        "message": f"{selected_pet.name} moved into {HOUSES[move_pet_to]['label']}.", "need": "house"
                    })
                    message = f"{selected_pet.name} settled into {HOUSES[move_pet_to]['label']}!"
            elif breed:
                house_count = sum(1 for p in pets if p.house_id == selected_house_id) + sum(1 for e in eggs if e["house_id"] == selected_house_id)
                info = best_breeding_pair(pets, selected_house_id, house_count, MAX_HOUSE_SIZE, now)
                if not info["ready"]:
                    raise ValueError(info["reason"] or "Not ready for a new nest yet.")
                parent_a = pet_by_id[info["pair"][0]["id"]]
                parent_b = pet_by_id[info["pair"][1]["id"]]
                parent_a.breed_cooldown_until = now + BREEDING_COOLDOWN
                parent_b.breed_cooldown_until = now + BREEDING_COOLDOWN
                parents_json = json.dumps([
                    {"id": parent_a.id, "name": parent_a.name},
                    {"id": parent_b.id, "name": parent_b.name},
                ])
                egg = {
                    "id": str(uuid.uuid4()), "species": info["species"], "bought_at": now,
                    "hatch_at": now + 2 * 3600, "hatched_at": None, "notified_at": None,
                    "house_id": selected_house_id, "parents": parents_json,
                    "harmony": info["harmony"] / 100.0,
                }
                eggs.append(egg)
                egg_by_id[egg["id"]] = egg
                for parent in (parent_a, parent_b):
                    events[parent.id].append({
                        "at": now, "kind": "NEST_CREATED",
                        "message": f"{parent_a.name} & {parent_b.name} welcomed a cozy {SPECIES[info['species']]['label'].lower()} nest!",
                        "need": "breeding",
                    })
                message = f"{parent_a.name} & {parent_b.name} prepared a cozy nest! It will hatch in two hours."
            elif hatch_name is not None:
                if selected_egg is None or selected_egg["hatched_at"] is None:
                    raise ValueError("Select a hatched egg before naming them")
                target_house = selected_egg["house_id"]
                raw_parents = selected_egg["parents"] if isinstance(selected_egg.get("parents"), list) else []
                child_id = str(uuid.uuid4())
                inherited = None
                lineage = None
                if len(raw_parents) == 2:
                    pa = pet_by_id.get(raw_parents[0]["id"])
                    pb = pet_by_id.get(raw_parents[1]["id"])
                    if pa and pb:
                        inherited = inherit_appearance(
                            pa.appearance, pb.appearance, child_id,
                            selected_egg["species"], harmony=float(selected_egg.get("harmony", 0.5)),
                        )
                        gen = max(pa.lineage.get("generation", 1), pb.lineage.get("generation", 1)) + 1
                        lineage = {"generation": gen, "parents": raw_parents, "birth_house": target_house}
                    else:
                        lineage = {"generation": 2, "parents": raw_parents, "birth_house": target_house}
                pet = Pet.create(now, hatch_name, selected_egg["species"], house_id=target_house,
                                 appearance=inherited, lineage=lineage, pet_id=child_id)
                pets.append(pet)
                pet_by_id[pet.id] = pet
                birth_msg = (f"{pet.name} (Gen {pet.lineage['generation']}) hatches and peeks out!"
                             if pet.lineage["generation"] > 1 else f"{pet.name} hatches and peeks out. Hello, world!")
                events[pet.id] = [{"at": now, "kind": "BIRTH", "message": birth_msg, "need": None}]
                eggs.remove(selected_egg)
                egg_by_id.pop(selected_egg["id"])
                selected_id, selected_pet, selected_egg, selected_house_id = pet.id, pet, None, target_house
                message = f"{pet.name} hatches and looks around."
            elif adopt_species is not None:
                if selected_egg is not None:
                    raise ValueError("Select a hatched pet or an empty house before adopting an egg")
                house_count = sum(1 for p in pets if p.house_id == selected_house_id) + sum(1 for e in eggs if e["house_id"] == selected_house_id)
                if house_count >= MAX_HOUSE_SIZE:
                    raise ValueError(f"{HOUSES[selected_house_id]['label']} has room for {MAX_HOUSE_SIZE} pets and eggs.")
                if adopt_species == "random":
                    candidates = [key for key, value in SPECIES.items() if value.get("adoptable")]
                    if len(candidates) < 2:
                        raise ValueError("Random eggs need more than one adoptable species.")
                    species, price = candidates[uuid.uuid4().int % len(candidates)], RANDOM_EGG_COST
                else:
                    if adopt_species not in SPECIES or not SPECIES[adopt_species].get("adoptable"):
                        raise ValueError("That species is not ready for adoption yet.")
                    species, price = adopt_species, SPECIES_EGG_COST
                if not _spend_buttons(pets, selected_pet, price):
                    owner_name = selected_pet.name if selected_pet else "Your household"
                    raise ValueError(f"{owner_name} needs {price} buttons for that egg.")
                egg = {"id": str(uuid.uuid4()), "species": species, "bought_at": now,
                       "hatch_at": now + 2 * 3600, "hatched_at": None, "notified_at": None,
                       "house_id": selected_house_id, "parents": "[]", "harmony": 0.5}
                eggs.append(egg)
                egg_by_id[egg["id"]] = egg
                if selected_pet is not None:
                    events[selected_pet.id].append({"at": now, "kind": "EGG_ADOPTED",
                        "message": f"{selected_pet.name} brought home a {SPECIES[species]['label'].lower()} egg.", "need": "egg"})
                else:
                    selected_id = egg["id"]
                    selected_egg = egg
                message = f"A {SPECIES[species]['label'].lower()} egg will hatch in two hours."
            elif selected_pet is not None:
                if name is not None:
                    Pet.create(now, name)
                    selected_pet.name = name.strip()
                    message = f"Your friend is now named {selected_pet.name}!"
                if notifications is not None:
                    if not isinstance(notifications, bool): raise ValueError("Notifications setting must be boolean")
                    selected_pet.settings["notifications"] = notifications
                if roaming is not None:
                    if roaming != "toggle" and not isinstance(roaming, bool): raise ValueError("Roaming setting must be boolean or toggle")
                    new_roam = (not selected_pet.settings.get("roaming", False)) if roaming == "toggle" else roaming
                    selected_pet.settings["roaming"] = new_roam
                    if new_roam and selected_pet.sleeping:
                        message = f"{selected_pet.name} will hop onto your desktop as soon as they wake up!"
                    else:
                        message = (f"{selected_pet.name} hops onto your desktop for a cozy stroll."
                                   if new_roam else f"{selected_pet.name} heads back to their cozy corner.")
                if roam_family is not None:
                    if roam_family != "toggle" and not isinstance(roam_family, bool): raise ValueError("Roam family setting must be boolean or toggle")
                    new_fam = (not selected_pet.settings.get("roam_family", False)) if roam_family == "toggle" else roam_family
                    selected_pet.settings["roam_family"] = new_fam
                    if new_fam:
                        selected_pet.settings["roaming"] = True
                    message = (f"The whole {HOUSES[selected_house_id]['label']} family is out for a stroll!"
                               if new_fam else f"{selected_pet.name} is strolling solo.")
                if action:
                    if (action == "buy" and item in TOYS and item not in selected_pet.inventory["items"]
                            and now >= selected_pet.cooldowns.get("buy", 0)):
                        price = TOYS[item]["price"]
                        shortfall = price - selected_pet.inventory["buttons"]
                        if shortfall > 0 and _spend_buttons([p for p in pets if p is not selected_pet], None, shortfall):
                            selected_pet.inventory["buttons"] += shortfall
                    new_events, message = act(selected_pet, action, now, item)
                    events[selected_pet.id].extend(new_events)
                    if action in ("pet", "play", "fetch", "treat", "walk"):
                        boost_house_pair_bonds(pets, selected_pet, amount=5.0 if action == "treat" else 3.0)
            elif name is not None or notifications is not None or roaming is not None or roam_family is not None or action:
                raise ValueError("That egg needs to hatch and be named first" if selected_egg else "Adopt or move a pet into this house first")

            for pet in pets:
                for event in events[pet.id]:
                    db.execute("INSERT INTO events(pet_id,at,kind,message,need,bond) VALUES(?,?,?,?,?,?)",
                               (pet.id, event["at"], event["kind"], event["message"], event["need"], event.get("bond", 0)))

            if claim_notice:
                egg_notice = next((egg for egg in eggs if egg["hatched_at"] is not None and egg["notified_at"] is None), None)
                if egg_notice:
                    egg_notice["notified_at"] = now
                    notice = f"Your {SPECIES[egg_notice['species']]['label'].lower()} egg has hatched."
            if claim_notice and notice is None:
                ordered = ([selected_pet] if selected_pet else []) + [pet for pet in pets if pet is not selected_pet]
                for pet in ordered:
                    if not pet.settings["notifications"] or now - pet.last_notification < 1800:
                        continue
                    candidate = db.execute("""SELECT at,message,need FROM events WHERE pet_id=?
                        AND kind='NEED_OPENED' AND at>? AND at>=? ORDER BY at DESC,id DESC LIMIT 1""",
                        (pet.id, pet.last_notification, now - 120)).fetchone()
                    if candidate and candidate["need"] in pet.calls and not pet.sleeping:
                        notice, pet.last_notification = candidate["message"], now
                        break

            for pet in pets:
                db.execute("INSERT INTO pets(id,state) VALUES(?,?) ON CONFLICT(id) DO UPDATE SET state=excluded.state",
                           (pet.id, json.dumps(pet.to_dict())))
            db.execute("DELETE FROM eggs")
            for egg in eggs:
                db.execute("INSERT INTO eggs(id,species,bought_at,hatch_at,hatched_at,notified_at,house_id,parents,harmony) VALUES(?,?,?,?,?,?,?,?,?)",
                           (egg["id"], egg["species"], egg["bought_at"], egg["hatch_at"], egg["hatched_at"],
                            egg["notified_at"], egg["house_id"], json.dumps(egg.get("parents") or []) if not isinstance(egg.get("parents"), str) else egg["parents"], float(egg.get("harmony", 0.5))))
            db.execute("INSERT INTO app_state(key,value) VALUES('selected_pet_id',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (selected_id,))
            db.execute("INSERT INTO app_state(key,value) VALUES('selected_house_id',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (selected_house_id,))

            roster = ([{"kind": "pet", "pet": pet} for pet in pets] +
                      [{"kind": "egg", "egg": egg} for egg in eggs])
            codex_row = db.execute("SELECT value FROM app_state WHERE key='codex'").fetchone()
            try:
                codex = json.loads(codex_row["value"]) if codex_row else {"species": [], "coats": [], "patterns": [], "rarities": []}
                if not isinstance(codex, dict): raise ValueError("Codex must be an object")
                for key in ("species", "coats", "patterns", "rarities"):
                    if not isinstance(codex.setdefault(key, []), list): raise ValueError(f"Codex {key} must be a list")
            except (json.JSONDecodeError, TypeError, ValueError) as exc:
                raise ValueError(f"Corrupt saved codex: {exc}") from exc
            for pet in pets:
                if pet.species not in codex["species"]:
                    codex["species"].append(pet.species)
                coat_key = f"{pet.species}:{pet.appearance.get('palette', 'classic')}"
                if coat_key not in codex["coats"]:
                    codex["coats"].append(coat_key)
                pat = pet.appearance.get("pattern", "classic")
                if pat not in codex["patterns"]:
                    codex["patterns"].append(pat)
                rarity = pet.appearance.get("rarity", "common")
                if rarity not in codex["rarities"]:
                    codex["rarities"].append(rarity)
            db.execute("INSERT INTO app_state(key,value) VALUES('codex',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                       (json.dumps(codex),))

            house_member_count = sum(1 for p in pets if p.house_id == selected_house_id) + sum(1 for e in eggs if e["house_id"] == selected_house_id)
            houses_state = {
                "selected": selected_house_id,
                "unlocked": sorted(unlocked_ids),
                "total_buttons": sum(p.inventory["buttons"] for p in pets),
                "breeding": best_breeding_pair(pets, selected_house_id, house_member_count, MAX_HOUSE_SIZE, now),
            }
            history = [] if selected_pet is None else [dict(event) for event in db.execute(
                "SELECT at,kind,message,need,bond FROM events WHERE pet_id=? ORDER BY at DESC,id DESC LIMIT 20", (selected_pet.id,))]
            subject = selected_pet if selected_pet is not None else selected_egg
        return subject, history, message, notice, roster, codex, houses_state

    def backup(self, destination):
        destination = Path(destination)
        if destination.exists():
            raise FileExistsError(f"Backup already exists: {destination}")
        if not destination.parent.is_dir():
            raise ValueError(f"Backup directory does not exist: {destination.parent}")
        fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent)
        os.close(fd)
        temp_path = Path(temporary)
        try:
            with self.connect() as source, closing(sqlite3.connect(temporary)) as target:
                source.backup(target)
                target.commit()
            try:
                os.link(temp_path, destination)
            except FileExistsError as exc:
                raise FileExistsError(f"Backup already exists: {destination}") from exc
        finally:
            temp_path.unlink(missing_ok=True)
        return destination

    def history(self, pet_id):
        with self.connect() as db:
            return [dict(event) for event in db.execute(
                "SELECT at,kind,message,need,bond FROM events WHERE pet_id=? ORDER BY at DESC,id DESC", (pet_id,))]
