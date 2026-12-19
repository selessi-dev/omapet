# Omapet Roadmap

**Omapet** is a cozy, low-maintenance desktop pet & pet-family companion built natively for **Omarchy** (Quickshell / Wayland) with a deterministic Python + SQLite core.

> **Design North Star:** Less Tamagotchi chore-list, more cozy desk companion. No sickness, no guilt, no care mistakes, no punishment. Just warm little friends with distinct personalities who stroll quietly across your desktop, bond over treats and play, live together in themed houses, and pass real coat genetics down to the next generation.

---

## Current Baseline (v0.9.0 — Published)

Everything below is implemented, tested, and published as `dante.omapet` (https://github.com/dpass47/omapet, installable via `omarchy plugin add`; default save `~/.local/state/omapet/pet.sqlite3`):

- **Omarchy 4.6 Native UI:** Rebuilt `PetPanel.qml`, `BarWidget.qml`, `RoamingPet.qml`, and `Service.qml` on `qs.Ui` (`Ui.Button`, `Ui.TextField`, `Ui.PopupCard`), `Commons.Color`, `Style.*` tokens, `i18n/en.json` translations, verified Material Design Nerd Font glyphs, `Text.PlainText` everywhere, keyboard petting, and `Style.reduceMotion` support.
- **6 Original Pixel-Art Species (16×16 bar + 24×24 detailed):**
  - **Beagle** (`dog` — Biscuit), **Labrador Retriever** (`labrador`), **Golden Retriever** (`golden`), **Poodle** (`poodle`), **Pug** (`pug`), and **Cat** (`cat`).
  - Each species ships 9 hand-crafted grids, grounded paws, 4-frame walk gait, sitting happy pose, play-bow / pounce pose, head-down eat pose, curled sleep pose, and mirrored spin turnaround.
- **Coat-Randomization-Ready Palette Engine (`assets/Coat.js`):**
  - 12 shared semantic pixel roles (`O I G H B S D W M C Y P`), breed-tuned palettes, procedural patterns (`classic`, `solid`, `saddle`, `speckled`, `tabby`, `calico`), and `Coat.fromHex(baseHex, markingHex)` for arbitrary color generation.
- **Transactional Core:** Stdlib Python + SQLite (`src/omapet/`, schema v4), atomic backups, CLI (`./omapet`), IPC (`omarchy-shell omapet ...`), 86 unit/integration tests, and multi-species sprite verifier (`node tests/check_sprites.js`).

---

## Milestone 1 — Screen-Edge Desktop Stroller (Complete ✓)

Replace the current rigid 5-minute static walk with a genuinely cozy, non-invasive desktop companion.

- **1-Click Roam Toggle:** Turn roaming on/off from the popup, bar middle-click, or IPC (`omarchy-shell omapet roam toggle`) — no 5-minute expiry timer.
- **Autonomous Bottom-Edge Stroller:**
  - Walks smoothly left and right along the bottom edge of the active monitor (`flipX` facing travel direction).
  - Natural behavior cycle: stroll → pause to sniff/look around → sit & wag → curl up for a short nap → stretch & wander again.
  - Strictly click-through except for the pet's hitbox; hides automatically in fullscreen, screen lock, or session idle; respects `Style.reduceMotion`.
- **Interactive Desktop Mini-Moments:**
  - Click the roaming pet to pet them (happy sit + heart + bond).
  - **Toss Ball / Drop Treat** onto the bottom screen floor so your pet bounds over to chase or munch it right on your desktop.
  - **Music Reaction:** Perks up with a subtle animated musical note and bouncy gait while `omarchy.media` is playing.
- **Toggleable Cozy 3D/2.5D Desktop Room & Favored Spots (Planned Follow-Up):**
  - Optional toggle right on the roaming surface to display a subtle, non-invasive 2.5D/3D room backdrop & corner zones anchored to the **left and right sides of the screen** (e.g., cozy bed/cushion nook on the left, food bowl & toy basket on the right).
  - Pets naturally stroll between favored places (heading to the left nook to curl up for a nap, trotting to the right spot to sniff toys or grab a bite, pausing in the center to keep you company).
- **Clean Separation:** Position, facing, and wander state remain volatile QML animation state — never polluting SQLite or care history.

---

## Milestone 2 — Gentle Rhythm & Cozy Care (Complete ✓)

Shift the simulation from Tamagotchi upkeep to a relaxing, rewarding daily companion.

- **Zero Guilt / Zero Punishment:**
  - Remove `CARE_MISTAKE`, sickness penalties, health decay, and stressful countdown deadlines.
  - Pets remain comfortable and healthy even if you ignore them for days.
- **Gentle Requests:**
  - Pets occasionally express a soft wish (craving a snack, wanting a brush/bath, or eager to play).
  - Answering grants bonus **Bond**, delighted reactions, and small cozy finds (buttons/treats). Ignoring a wish simply lets it fade peacefully with no penalty.
- **Treats, Snacks & Favorites:**
  - Expand beyond a single generic treat into a cozy pantry (e.g., *Peanut Biscuit*, *Salmon Bite*, *Crunchy Bone*, *Berry Puff*, *Cheese Cube*, *Catnip Leaf*).
  - Each pet has a **favorite treat** and **favorite toy** derived from their identity; discovering and sharing favorites boosts Bond, happiness, and breeding harmony.
- **Cozy Status View:** Clean, compact Bond & Mood display in the popup (no spreadsheet clutter).

---

## Milestone 3 — Coat Genetics & Randomized Appearance (Complete ✓)

Unlock rich visual variety across every breed using real, inheritable coat genetics.

- **Genetic Coat Model (`appearance` v2, backward-compatible with v1):**
  - Each pet carries visible phenotype + hidden recessive genes:
    - **Base coat hue/palette** (breed-authentic ranges + rare shades like rose-apricot, cream, blue-tick, liver, silver, tortoiseshell, tuxedo, Siamese).
    - **Pattern gene** (`solid`, `saddle`, `tabby`, `speckled`, `calico`, `tuxedo`).
    - **Marking & accent genes** (white socks/bib/blaze intensity, collar color, rare subtle trait/shimmer).
  - Adopting a new pet rolls randomized, breed-authentic genetics so no two pets look identical.
- **Coat Codex:** A cozy collection page in the popup displaying discovered breeds, coat colors, patterns, and rare traits.

---

## Milestone 4 — Themed Houses & Pet Families (Complete ✓)

Evolve Omapet from a 3-slot roster into multiple cozy homes you can visit and cycle through.

- **Multiple Themed Houses (`houses` table in SQLite, automatic migration):**
  - Start with **Sunny Cottage**; unlock additional themed homes (**Pine Cabin**, **Sunlit Garden**, **Starlight Loft**) naturally through bonding and milestones.
  - Each house supports a **family of 2–4 pets** (plus an active nest/baby slot), with its own room style, placed furniture, toys, and keepsakes.
- **House & Family Switcher:**
  - Clean house selector + family member strip in the popup so you can check in on your Beagle family in the Cottage, then flip over to your Cat family in the Loft.
  - Choose whether your **active pet** or **house pair** strolls on the desktop.
- **Cozy Adoption:** Adopt any available starter breed (`Beagle`, `Labrador`, `Golden`, `Poodle`, `Pug`, `Cat`) directly into any house with space, with a quick preview of their randomized arrival.

---

## Milestone 5 — Bonding, Harmony & Genetics-Driven Breeding (Complete ✓)

Let pet families grow naturally with meaningful, non-grindy breeding mechanics.

- **Same-Species Family Breeding:**
  - Two adult pets of the same species sharing a house build **Pair Bond** alongside your personal **Bond** with each pet.
- **What Influences Breeding Chance & Rarity:**
  - **Bond & Pair Harmony:** High personal bond, time spent together in the same house, and complementary personalities (`curious` / `cozy` / `bouncy`).
  - **Cozy Care & Favorites:** Giving favorite treats, playing together, and having cozy house furniture (e.g., soft cushion/bed) noticeably boosts **Harmony** and rare-mutation odds.
  - **User Control:** When harmony peaks, the house offers a cozy *"Welcome a new arrival?"* prompt (so houses never fill unexpectedly).
- **Genetic Inheritance & Mutations:**
  - Puppies and kittens blend or inherit parent base coats (HSL/RGB blending via `Coat.fromHex` or dominant/recessive allele picks), patterns, and markings.
  - Recessive traits can skip a generation and reappear; high harmony gives a gentle boost to rare coat mutations.
- **Family Tree:** Compact lineage view per pet showing parents, house origin, generation, and inherited traits.

---

## Milestone 6 — Hardening & Quality-of-Life (in progress)

The six-species roster is considered complete for now; new species (Corgi, Shiba Inu, Husky, Dachshund, Fox, Frog, Owl, T-rex) are deferred until hardening is done. Stage 3 cleanup resolved the legacy entries: `dinosaur`, `alien`, and `giraffe` (no art/UI path or references) were removed from `species.json`; `blob` is kept as a documented, non-adoptable internal fallback for existing saves (`assets/Blob.js`, `PetSprite.qml`).

- **Hardening first:** bug fixes and regression tests around save integrity (corrupt/newer-schema saves, concurrent transactions, clock rollback, migrations v1–v4), input validation, and QML null-safety. No new features until the current surface is stable.
- **Cozy House & Seasonal Details (deferred):** Subtle time-of-day window lighting, seasonal room accents, extra beds/toys/plants.
- **Settings (deferred):** Configurable quiet hours / notification style and optional multi-monitor edge preference.
- **Companion TUI (down the line, fun):** An optional terminal companion (`./omapet tui`) — ideally with a small mini-game (e.g. fetch/catch) reusing the existing simulation, not a spreadsheet UI.

---

## Engineering Guardrails

- **Stdlib Python + SQLite** in `src/omapet/`; zero pip dependencies, transactional saves, never silently reset a save on error.
- **Volatile desktop state stays in QML/integrations** — never write window titles, apps, or screen coordinates into SQLite.
- **Native Omarchy 4.6 UI only:** `qs.Ui`, `Commons.Color`, `Style.*`, `Commons.Translations`, `Text.PlainText`, `Style.reduceMotion`, zero idle timers.
- **Art stays separate from simulation:** Every new species must pass `node tests/check_sprites.js` across all poses, moods, frames, and randomized coat tests.
