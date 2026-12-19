# Omapet CLI

All commands use the same transactional SQLite boundary as the popup and native
IPC. A command either completes with its events and state saved together, or it
fails without replacing the save.

## Invocation

```sh
./omapet [--db PATH] [--json] COMMAND [ARGUMENT]
```

Run `./omapet --help` or `./omapet COMMAND --help` for argparse's local usage text.

- `--db PATH` uses an alternate save. Use a new `/tmp` database for development
  or desktop checks, never your real save.
- `--json` emits the current protocol-v1 snapshot after a command. It includes
  identity, needs, calls, missed_calls, recent history, personality/trick, room,
  inventory, and settings.
- The default save is `$XDG_STATE_HOME/omapet/pet.sqlite3`, falling back to
  `~/.local/state/omapet/pet.sqlite3`.

On a fresh save, `status` (and other stateful commands) enters first-run
onboarding instead of auto-adopting: choose a species with
`start SPECIES NAME` (e.g. `./omapet start dog Biscuit`). `stream`/`check-in`
also surface the onboarding snapshot. `status` also advances elapsed
simulation, so use a read-only SQLite query rather than it when observing an
active save without a write.

## Care Commands

| Command | Result | Limits |
| --- | --- | --- |
| `status` | Shows the current pet state. | Advances and persists elapsed time. |
| `name NAME` | Renames the pet. | Name must be 1-40 printable characters. |
| `feed` | Reduces hunger by 35 and affection +1; can close a hunger call. | Refuses below 15 hunger; 10-second cooldown. |
| `treat [SNACK]` | Gives a cozy treat (`biscuit`, `salmon`, `bone`, `berry`, `cheese`, `catnip`). Discovering a pet's favorite treat gives bonus Bond & joy! | 5-minute cooldown. |
| `pet` | Raises happiness by 8 and affection by 2; answers attention. | 30-second cooldown. |
| `play` | Raises happiness by 20 and affection by 3; costs 10 energy, 5 hunger, and 3 cleanliness. | Needs 15 energy; 90-second cooldown. |
| `fetch` | Answers attention with personality-specific happiness, energy, affection, and attention-delay effects. | Needs 15 energy; 2-minute cooldown. |
| `walk` | With attention open, raises happiness by 14 and affection by 3; costs 8 energy, 4 hunger, and 3 cleanliness. Otherwise starts only a visual walk. | Needs 20 energy; 5-minute cooldown. |
| `train` | Practices or performs the pet's signature trick. | Needs 20 energy; 10-minute cooldown. Three sessions teach Inspect, Snuggle, or Spin. |
| `clean` | Sets cleanliness to 100 and can close a cleanliness call. | Available while asleep; 10-second cooldown. |
| `medicine` | Legacy no-op kept for old saves/UI: pets are always healthy under Gentle Rhythm, so it changes nothing. | Available while asleep; 10-second cooldown. |
| `sleep` | Starts an eight-hour manual sleep. | Available while asleep. |
| `wake` | Wakes the pet and suppresses night sleep for two hours. | Available while asleep. |

Actions other than `wake`, `clean`, `medicine`, `room`, shop commands, and
`sleep` refuse while the pet is asleep. Unanswered wishes fade peacefully with
no penalty (Gentle Rhythm); health never decays.

When no attention call is open, `walk` instead starts a maximum five-minute
visual desktop walk. This special behavior is otherwise inert: it changes no
needs or rewards. The persistent roam stroller is controlled separately with
`roam` / `roam-family` (no expiry timer).

## Houses, Roster And Eggs

Each house holds at most 4 pets and eggs (plus an active nest/baby slot).
`select-pet PET_ID` persists the active roster member (and switches to their
house). Every hatched pet advances normally even while unselected.

| Command | Result |
| --- | --- |
| `start SPECIES NAME` | First-run only: creates the first pet (adoptable species). |
| `adopt SPECIES` | Spends 10 buttons for an egg of an adoptable species. `adopt random` spends 6 for a random adoptable species. |
| `select-pet PET_ID` | Makes a roster member active. |
| `check-in` | Selects a newly hatched egg when one awaits naming. |
| `hatch NAME` | Names the active hatched egg and creates the pet. |
| `select-house HOUSE_ID` / `unlock-house HOUSE_ID` | Switch to / unlock a themed house (`cottage`, `cabin`, `garden`, `loft`; prices 0/8/10/12 buttons). |
| `move-pet HOUSE_ID` | Moves the active pet to another unlocked house with space. |
| `breed` | Welcomes a nest egg from a harmonious same-species adult pair in the active house (harmony ≥ 50, 24-hour parent cooldown). |

Six species are adoptable: `dog` (Beagle), `labrador`, `golden`, `poodle`,
`pug`, and `cat`. Eggs hatch after two hours and display in the bar/popup until
named. `blob` remains in `species.json` as a non-adoptable internal fallback
only: it renders via `assets/Blob.js` and existing saves may reference it.
`dinosaur`, `alien`, and `giraffe` had no art/UI path or references and were
removed in Stage 3 cleanup.

## Hearth And Shop

| Command | Result |
| --- | --- |
| `room` | Cycles the popup-only hearth: sunny, cozy, then night. |
| `buy rope` | Spends 2 buttons on Rope and selects it. |
| `buy bell` | Spends 3 buttons on Bell and selects it. |
| `select ball\|rope\|bell` | Selects an owned toy for play/fetch wording and props. |
| `buy cushion` | Spends 2 buttons and auto-places Cushion. |
| `buy shelf` | Spends 3 buttons and auto-places Shelf. |
| `buy stool` | Spends 4 buttons and auto-places Stool. |
| `place cushion\|shelf\|stool` | Toggles placement of an owned furniture item. |

Every pet starts with Ball. Buttons are pet-owned, bounded to 99, and are not a
score, rank, achievement, or care resource. Toys and furniture never alter care
values, growth, health, personality, background rates, or desktop behavior.
Furniture is fixed-position popup art only: there is no placement grid or
freeform positioning.

## History, Stream, And Integration

| Command | Result |
| --- | --- |
| `history` | Prints the complete append-only event journal in chronological order. |
| `stream` | Emits a JSON snapshot every five seconds and claims eligible notifications. Stop with `Ctrl-C`. |
| `waybar` | Emits one Waybar custom-module JSON record. It is a compatibility adapter, not the native sprite UI. |
| `notifications on\|off` | Persists the desktop-notification preference. |
| `roam on\|off\|toggle` | Toggles the autonomous bottom-screen-edge desktop stroller. |
| `roam-family on\|off\|toggle` | Lets awake pets in your active house stroll together on the desktop. |
| `backup DESTINATION` | Creates a new atomic SQLite backup and refuses to overwrite a file. |

The native plugin exposes matching action routes through `omarchy-shell`:

```sh
omarchy-shell omapet care pet
omarchy-shell omapet treat salmon
omarchy-shell omapet buy rope
omarchy-shell omapet select rope
omarchy-shell omapet place cushion
omarchy-shell omapet notifications false
omarchy-shell omapet roam toggle
omarchy-shell omapet toss
omarchy-shell omapet dropTreat
omarchy-shell omapet breed
```

Native IPC starts the corresponding action and returns `started` when the QML
service accepts it. The JSON stream supplies the completed state asynchronously.
