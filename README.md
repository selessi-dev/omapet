# Hearth Pet

A persistent little creature living in the Omarchy desktop. The v0.1 simulation
and native QML integration are validated locally; the expanded v0.2 personality,
fetch, trick-training, walk, hearth, toy-basket, and furniture slice is
implemented. It is not yet a finished release.

## Try the working core

Requires Python 3.10+ with SQLite (tested with system Python 3.14.7). No pip dependencies.

```sh
./pet status
./pet name Biscuit
./pet feed
./pet pet
./pet play
./pet fetch
./pet walk
./pet adopt dog
./pet select-pet PET_ID
./pet hatch NAME
./pet buy rope
./pet select rope
./pet buy cushion
./pet place cushion
./pet room
./pet train
./pet clean
./pet sleep
./pet wake
./pet history
./pet --json status
./pet notifications off
./pet backup /path/to/pet-backup.sqlite3
```

Other actions: `treat`, `medicine`. `history` prints the full care journal; the
popup keeps its recent-memory view short. The first command adopts Biscuit, a pocket dog.
See the complete [CLI reference](docs/cli.md) for every command, constraint,
JSON/stream behavior, and native IPC equivalent.
New pets use an original code-native farm-dog sprite. The bar uses compact
16×16 art; the opened panel uses a more detailed 24×24 version, both with
uniform scaling and bounded animations. Existing blob saves remain valid and
keep their classic renderer; no save migration or reset is needed.
Each new pet also receives a permanent, cosmetic coat palette and pattern from
its UUID. Honey/solid is common, cocoa/saddle is uncommon, and silver/speckled
is rare; palette and pattern roll independently so future species can share the
same appearance identity. Existing saves retain their original classic colors.
Coats are visual only: they never affect care, personality, growth, or rewards.
Each pet receives a permanent `curious`, `cozy`, or `bouncy` personality from
its UUID; this changes interaction wording and fetch rewards without changing
background need rates. Three cooldown-spaced `train` sessions teach the pet its
intrinsic signature trick: Inspect, Snuggle, or Spin.
Later training actions let it perform that trick; this is pet progression, not
 an owner score. `walk` is an optional shared loop with bounded companionship
benefits and small energy, hunger, and cleanliness costs when an attention call
is open. Otherwise it is a five-minute visual-only desktop walk: no care values,
rewards, cooldown, or history change. The toy basket starts with a ball. The first successful
walk each local day finds one pet-owned button; a rope costs two buttons and a
bell costs three. Use `buy ITEM` and `select ITEM` to manage the basket. Toys
change only play/fetch wording and code-native props, never care values, growth,
health, personality, or owner standing. This is a bounded currency system: no
item quantities, consumables, random drops, selling, shop rotation, or achievements.
The same small shop carries popup-only hearth furniture: Cushion for two buttons,
Shelf for three, and Stool for four. Buying furniture places it in its fixed
hearth spot; `place ITEM` toggles it on or off while preserving ownership. There
is no placement grid, freeform positioning, care effect, reward effect, owner
ranking, or desktop context.
The popup also has a persistent, cosmetic hearth corner. Cycle its sunny, cozy,
and night styles from the Hearth button; it changes no care values or rewards.
New pets receive one UUID-derived popup-only keepsake: a sprig, teapot, or lamp.
It is not earned or placeable, has no inventory or currency state, and never
changes care, rewards, personality, or growth. Existing hearth saves retain no
keepsake by default so their appearance does not change unexpectedly.
Each hearth has three total roster slots for pets and eggs. A dog egg costs ten
buttons, hatches after two hours, always notifies, and must be named from the
next popup check-in before it becomes a pet. Pets retain separate needs, care
history, rooms, toys, and personalities; popup arrows select the active one.
Cat, T-rex dinosaur, alien, and giraffe are listed as planned species but cannot
be adopted until their original sprites are ready.
The default save is `$XDG_STATE_HOME/hearth-pet/pet.sqlite3`, falling back to
`~/.local/state/hearth-pet/pet.sqlite3`. To experiment without creating your real pet:

```sh
./pet --db /tmp/hearth-sandbox.sqlite3 status
```

`./pet stream` emits one JSON snapshot every five seconds and handles optional
`notify-send` notifications. Closing it does not lose the pet. `./pet waybar`
produces a single Waybar custom-module JSON record; this is a text-face fallback,
not a pixel sprite implementation for Waybar.

For development-only desktop notification checks, do not wait for elapsed wall
time or alter a normal observation save. Create a separate `/tmp` save and
advance it in one-minute `Store.transact` steps with explicit timestamps ending
at the present. Install the plugin temporarily with `--replace --db` pointing
to that save, observe the native QML stream claim and resolve the call through
IPC, then reinstall it against the passive observation save. This is a
deterministic integration check, not balance evidence; record real-session
timing separately. To exercise an immediate wake path, create the temporary
pet eight hours before the present, issue `sleep`, then transact every minute
through the present; the persisted `WAKE` and due attention call can be observed
by the native stream without moving the passive save into the future.

No Waybar configuration is shipped: this project targets Omarchy's native
Quickshell bar, and the installer never edits Waybar. The `waybar` command is
available if a user chooses to wire the compatibility adapter into their own setup.

`backup` makes an atomic SQLite copy at a new, explicit destination. It refuses
to overwrite an existing file, and the original save is never modified.

```sh
/usr/bin/python -m unittest discover -s tests -v
```

For the code-native sprite grids and their animation bounds, run the optional
development check (Node is not a runtime dependency):

```sh
node tests/check_sprites.js
```

## Local plugin install

Install a self-contained user plugin with Omarchy's supported plugin commands:

```sh
./hearth-install install
```

The installer refuses to overwrite an existing `local.hearth-pet` plugin unless
given `--replace`, and backs up `shell.json` before changing the bar layout. For
an isolated desktop test, pass `--db /tmp/hearth-pet-test.sqlite3`. Remove the
plugin with `./hearth-install uninstall`; this never deletes the SQLite pet save.
When replacing an installed plugin, the bar briefly restarts so the refreshed
service and its configured save path take effect.

The local plugin installer requires Omarchy's `omarchy` command and
`/usr/bin/python` with the standard-library `sqlite3` module. It was validated
against Omarchy 4.0.4-1. `notify-send` is optional: without it, care state still
persists but desktop notifications are skipped. Omarchy's manifest schema v1 has
no dependency declaration or resolver, so these requirements are checked by the
installer and documented here rather than added as unsupported manifest fields.

## Distribution

Hearth Pet is intentionally local-only for now: it has no Git remote, is not
published as an Omarchy plugin, and the installer uses the `local.hearth-pet`
namespace. After the local v0.1 work is complete, it may be prepared for a
GitHub repository by reviewing the history and files for private paths, saves,
screenshots, and machine-specific configuration before adding a remote. That is
a source-sharing decision, not a request to publish the plugin.

The installed service also exposes a narrow native action hook for Omarchy
hotkeys or automation: `omarchy-shell hearth-pet care pet`. Supported actions
are the same care actions shown in the popup. Toy commands are
`omarchy-shell hearth-pet buy rope` and `omarchy-shell hearth-pet select rope`.
Furniture uses `omarchy-shell hearth-pet buy cushion` and
`omarchy-shell hearth-pet place cushion`.
Notification state can be changed with `omarchy-shell hearth-pet notifications false`.

## Architecture

- `hearthpet/model.py`, `hearthpet/appearance.py`, `species.json`: serializable identity, species registry, cosmetic identity, personalities, trick state, room state/furniture, and toy basket.
- `hearthpet/engine.py`: deterministic elapsed-time simulation, actions, care episodes, personality effects, training, timed visual walks, room selection, toy-basket, and furniture transactions.
- `hearthpet/store.py`: transactional SQLite persistence, roster selection, inert eggs, and notification claims.
- `hearthpet/presentation.py`: versioned JSON view and Waybar adapter.
- `hearthpet/notifications.py`: optional freedesktop notifications.
- `hearthpet/cli.py`, `pet`: shared CLI/UI command boundary and background stream.
- `Service.qml`: shell-owned stream process and command responses.
- `integrations/desktop_context.py`, `desktop-context`: volatile Hyprland/session context adapter for QML only.
- `BarWidget.qml`, `PetPanel.qml`, `PetSprite.qml`: native UI.
- `assets/Dog.js`, `assets/Blob.js`, `assets/Coat.js`, `assets/Props.js`, `assets/Room.js`, `assets/Toys.js`, `assets/Furniture.js`: original code-native pet art, coat palettes, shared overlays, legacy blob art, popup hearth palettes, toy labels, and furniture labels, separate from simulation.

The planned v0.3 desktop context boundary is documented in
[`docs/v0.3-desktop-adapter.md`](docs/v0.3-desktop-adapter.md). It is volatile
presentation state only; it does not enter the simulation or pet save. The
native desktop pet perches on the active window, moves between three workspace
positions, responds visually to currently playing media, and hides during idle,
lock, fullscreen, or adapter failure. Its small visible hit area only pets the
creature through the existing transaction boundary.

The installed Omarchy 4.0.4-1 uses Quickshell, not Waybar. The user approved
building for that native bar, with a basic Waybar compatibility adapter.
The root `manifest.json` follows Omarchy's plugin contract. The project does not
need a separate HTTP server, Python GUI toolkit, or systemd service. QML owns the
stream lifecycle. CLI actions and the stream share serialized SQLite transactions.

v0.1 uses Cozy rules. Needs update in one-minute steps; hunger rises while other
needs fall. A gap over five minutes is considered offline: at most eight hours
are simulated, at a quarter decay rate, with attention deadlines postponed and no
offline care mistakes. Night sleep is 23:00–07:00 local time. Manual sleep lasts
eight hours; waking overrides night sleep for two hours. Health has a recoverable
floor of 20. Growth is age-based for now; branching evolution is deferred.

For precise implementation status, known issues, and the next task, read
[ROADMAP.md](ROADMAP.md). The command reference is [docs/cli.md](docs/cli.md);
architecture research is in [docs/research.md](docs/research.md).
