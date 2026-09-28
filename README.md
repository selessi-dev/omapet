# Hearth Pet

A persistent little creature living in the Omarchy desktop. The v0.1 simulation
and native QML integration are validated locally; a narrow v0.2 personality and
fetch interaction slice is underway. It is not yet a finished release.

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
background need rates. Fetch uses the pet's default imaginary ball, so it does
not introduce an inventory or currency system. Three cooldown-spaced `train`
sessions teach the pet its intrinsic signature trick: Inspect, Snuggle, or Spin.
Later training actions let it perform that trick; this is pet progression, not
an owner score. `walk` is an optional shared loop with bounded companionship
benefits and small energy, hunger, and cleanliness costs; it has no location,
desktop context, inventory, or currency state.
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
are the same care actions shown in the popup. Notification state can be changed
with `omarchy-shell hearth-pet notifications false`.

## Architecture

- `hearthpet/model.py`, `hearthpet/appearance.py`, `species.json`: serializable identity, species definitions, cosmetic identity, personalities, and trick state.
- `hearthpet/engine.py`: deterministic elapsed-time simulation, actions, care episodes, personality effects, training, and walks.
- `hearthpet/store.py`: transactional SQLite persistence and notification claims.
- `hearthpet/presentation.py`: versioned JSON view and Waybar adapter.
- `hearthpet/notifications.py`: optional freedesktop notifications.
- `hearthpet/cli.py`, `pet`: shared CLI/UI command boundary and background stream.
- `Service.qml`: shell-owned stream process and command responses.
- `BarWidget.qml`, `PetPanel.qml`, `PetSprite.qml`: native UI.
- `assets/Dog.js`, `assets/Blob.js`, `assets/Coat.js`: original code-native art, semantic coat palettes, and legacy blob art, separate from simulation.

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
[ROADMAP.md](ROADMAP.md). Architecture research is in [docs/research.md](docs/research.md).
