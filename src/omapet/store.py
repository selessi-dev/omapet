"""SQLite unit of work. Every command advances + acts + saves in one transaction."""
from contextlib import closing, contextmanager
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import uuid
from .engine import act, advance
from .model import HOUSES, MAX_HOUSE_SIZE, Pet, SPECIES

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
            if version not in (0, 1, 2, 3):
                raise ValueError(f"Save schema {version} is newer than this program supports")
            db.executescript("""
                CREATE TABLE IF NOT EXISTS pets (id TEXT PRIMARY KEY, state TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY, pet_id TEXT NOT NULL, at REAL NOT NULL,
                    kind TEXT NOT NULL, message TEXT NOT NULL, need TEXT);
                CREATE INDEX IF NOT EXISTS events_pet_time ON events(pet_id, at);
                CREATE TABLE IF NOT EXISTS app_state (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS eggs (
                    id TEXT PRIMARY KEY, species TEXT NOT NULL, bought_at REAL NOT NULL,
                    hatch_at REAL NOT NULL, hatched_at REAL, notified_at REAL,
                    house_id TEXT NOT NULL DEFAULT 'cottage'
                );
                CREATE TABLE IF NOT EXISTS houses (
                    id TEXT PRIMARY KEY, name TEXT NOT NULL, theme TEXT NOT NULL, unlocked_at REAL NOT NULL
                );
            """)
            egg_cols = {row["name"] for row in db.execute("PRAGMA table_info(eggs)")}
            if "house_id" not in egg_cols:
                db.execute("ALTER TABLE eggs ADD COLUMN house_id TEXT NOT NULL DEFAULT 'cottage'")
            db.execute(
                "INSERT OR IGNORE INTO houses(id, name, theme, unlocked_at) VALUES('cottage', 'Sunny Cottage', 'cottage', 0)"
            )
            db.execute("PRAGMA user_version=3")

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
                 hatch_name=None, check_in=False, select_house=None, unlock_house=None, move_pet_to=None):
        notice = None
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            pets = [Pet(**json.loads(row["state"])) for row in db.execute("SELECT id,state FROM pets ORDER BY rowid")]
            eggs = [dict(row) for row in db.execute("SELECT * FROM eggs ORDER BY rowid")]
            for egg in eggs:
                egg.setdefault("house_id", "cottage")
            unlocked_rows = [dict(row) for row in db.execute("SELECT * FROM houses ORDER BY rowid")]
            unlocked_ids = {row["id"] for row in unlocked_rows}
            if "cottage" not in unlocked_ids:
                db.execute("INSERT OR IGNORE INTO houses(id,name,theme,unlocked_at) VALUES('cottage','Sunny Cottage','cottage',?)", (now,))
                unlocked_ids.add("cottage")

            events = {pet.id: advance(pet, now) for pet in pets}
            if not pets and not eggs:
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
            elif hatch_name is not None:
                if selected_egg is None or selected_egg["hatched_at"] is None:
                    raise ValueError("Select a hatched egg before naming them")
                target_house = selected_egg["house_id"]
                pet = Pet.create(now, hatch_name, selected_egg["species"], house_id=target_house)
                pets.append(pet)
                pet_by_id[pet.id] = pet
                events[pet.id] = [{"at": now, "kind": "BIRTH", "message": f"{pet.name} hatches and peeks out. Hello, world!", "need": None}]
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
                       "house_id": selected_house_id}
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
                if notifications is not None:
                    selected_pet.settings["notifications"] = notifications
                if roaming is not None:
                    new_roam = (not selected_pet.settings.get("roaming", False)) if roaming == "toggle" else bool(roaming)
                    selected_pet.settings["roaming"] = new_roam
                    message = (f"{selected_pet.name} hops onto your desktop for a cozy stroll."
                               if new_roam else f"{selected_pet.name} heads back to their cozy corner.")
                if roam_family is not None:
                    new_fam = (not selected_pet.settings.get("roam_family", False)) if roam_family == "toggle" else bool(roam_family)
                    selected_pet.settings["roam_family"] = new_fam
                    if new_fam:
                        selected_pet.settings["roaming"] = True
                    message = (f"The whole {HOUSES[selected_house_id]['label']} family is out for a stroll!"
                               if new_fam else f"{selected_pet.name} is strolling solo.")
                if action:
                    new_events, message = act(selected_pet, action, now, item)
                    events[selected_pet.id].extend(new_events)
            elif name is not None or notifications is not None or roaming is not None or roam_family is not None or action:
                raise ValueError("That egg needs to hatch and be named first" if selected_egg else "Adopt or move a pet into this house first")

            for pet in pets:
                for event in events[pet.id]:
                    db.execute("INSERT INTO events(pet_id,at,kind,message,need) VALUES(?,?,?,?,?)",
                               (pet.id, event["at"], event["kind"], event["message"], event["need"]))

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
                db.execute("INSERT INTO eggs(id,species,bought_at,hatch_at,hatched_at,notified_at,house_id) VALUES(?,?,?,?,?,?,?)",
                           (egg["id"], egg["species"], egg["bought_at"], egg["hatch_at"], egg["hatched_at"], egg["notified_at"], egg["house_id"]))
            db.execute("INSERT INTO app_state(key,value) VALUES('selected_pet_id',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (selected_id,))
            db.execute("INSERT INTO app_state(key,value) VALUES('selected_house_id',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (selected_house_id,))

            roster = ([{"kind": "pet", "pet": pet} for pet in pets] +
                      [{"kind": "egg", "egg": egg} for egg in eggs])
            codex_row = db.execute("SELECT value FROM app_state WHERE key='codex'").fetchone()
            codex = json.loads(codex_row["value"]) if codex_row else {"species": [], "coats": [], "patterns": [], "rarities": []}
            for key in ("species", "coats", "patterns", "rarities"):
                codex.setdefault(key, [])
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

            houses_state = {
                "selected": selected_house_id,
                "unlocked": sorted(unlocked_ids),
                "total_buttons": sum(p.inventory["buttons"] for p in pets),
            }
            history = [] if selected_pet is None else [dict(event) for event in db.execute(
                "SELECT at,kind,message,need FROM events WHERE pet_id=? ORDER BY at DESC,id DESC LIMIT 20", (selected_pet.id,))]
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
        try:
            with self.connect() as source, closing(sqlite3.connect(temporary)) as target:
                source.backup(target)
                target.commit()
            Path(temporary).replace(destination)
        except BaseException:
            Path(temporary).unlink(missing_ok=True)
            raise
        return destination

    def history(self, pet_id):
        with self.connect() as db:
            return [dict(event) for event in db.execute(
                "SELECT at,kind,message,need FROM events WHERE pet_id=? ORDER BY at DESC,id DESC", (pet_id,))]
