# Development checkpoint — 2026-09-26

## Current state

**v0.1 is not complete.** Working, tested simulation/CLI foundation plus a live,
isolated native UI smoke test. Production installation and interaction validation
remain unfinished.
Project: `/home/dante/Work/hearth-pet`. Working name: Hearth Pet.
Plugin ID: `local.hearth-pet` (choose a publishing namespace before release).

`local.hearth-pet` is enabled as a temporary user-plugin test harness. It imports
the worktree QML and stores its pet at `/tmp/hearth-pet-omarchy-test.sqlite3`, not
the normal save path. It may be disabled/removed with `omarchy plugin disable` /
`omarchy plugin remove`; the project has no production installer yet. No real pet
save has been created by development tests. No git remote or public release exists.

## Implemented and tested

- Persistent UUID, name, blob species, age, baby/child/adolescent/adult stages.
- Hunger, happiness, energy, cleanliness, health, affection.
- Feed, treat, pet, play, wash/clean, medicine, sleep, wake.
- Real elapsed time, minute-step simulation, timestamp rollback guard.
- Gentle capped offline progression; preserves the creature across app shutdowns.
- Individual hunger, hygiene, health and attention care episodes with deadlines.
- Answered calls, recovery after a miss, one care mistake per unresolved episode.
- Dirty-at-bedtime mistake; nightly and manual sleep; action cooldowns.
- SQLite atomic transactions, schema version guard, concurrent command safety.
- Append-only care history, last 20 events exposed by CLI/view.
- Corrupt saves fail visibly and are never silently reset.
- JSON protocol v1; CLI and UI use the same engine/store.
- Persistent notification toggle, coalesced notification claims with 30-minute cooldown.
- Care calls resolve whenever hunger, hygiene, or health recover past their
  thresholds, including treat and passive health recovery.
- Notification claims only select calls that remain open.
- Care history is timestamp-ordered; offline RETURN follows elapsed-time events.
- Waybar single-record text-face JSON adapter, escaped tooltip text.

22 unit/integration tests pass, including concurrent commands, rollback, corrupt
saves, newer schema rejection, offline cap, midnight sleep, missed-call deduplication,
notification claims, recovery thresholds, and offline history ordering. Real
notification delivery has NOT been exercised.

## Runtime-verified in an isolated test harness

- The manifest validates with `omarchy plugin validate` against installed Omarchy.
- Service started in the live Omarchy shell and created only the `/tmp` test save.
- `bar.shell.serviceFor("local.hearth-pet")` supplied data to the bar and popup.
- Sprite, themed popup, and controls rendered in a screenshot; popup summon worked.
- Shell logs after loading contain no Hearth QML/runtime errors.
- CLI wake/feed actions persisted to the isolated database and the stream reflected them.

## Written but not fully runtime-verified

- Omarchy service + bar-widget manifest.
- Shell-owned Python stream with retry and QML action process.
- QML action-process clicks, right-click petting, mute toggle, and outside-click dismissal.
- Service restart with the production self-contained plugin package.

`qmllint` ran, but standalone lint cannot resolve Omarchy's `qs.Ui` and
`qs.Commons` imports without a shell import context. It also warns about
Quickshell's `QProcess::ExitStatus` type metadata. These results are **not** proof
that the UI works. An initially ambiguous `BarWidget` type was changed to
`Ui.BarWidget` using an explicit import alias.

## Known gaps / edge cases to fix

- No install/uninstall helper, packaged dependency metadata, or Waybar config example.
- UI command errors and stream errors share one error string; a subsequent stream
  snapshot can clear an action error too quickly. Verify and make feedback durable.
- CLI `history` only exposes the latest 20 events despite retaining all in SQLite.
- Five-minute-gap detection is an offline heuristic, **not AFK detection**. A running
  stream still accrues ordinary care needs while the user is AFK. Hyprland/idle
  integration is scheduled for v0.3; do not claim otherwise.
- No backup/export command; SQLite protects transactions but not disk loss.
- Cozy-only; personality field is placeholder metadata with no behavioral effect yet.
- Growth is age-based; history-influenced evolution is not implemented.
- Placeholder species/art only. No thirst, inventory, toys, training, roaming, or death.
- Balance values and sleep schedule need real user playtesting and settings later.

## EXACT NEXT TASK

**Turn the source-linked live test into a self-contained, reversible local install
and complete UI interaction validation.**

1. Read `AGENTS.md`, this roadmap, and the Omarchy `plugins.md` skill guide.
2. Add a minimal, self-contained install/uninstall helper that copies the complete
   plugin to `~/.config/omarchy/plugins/local.hearth-pet`, backs up shell layout
   before enabling, and never deletes the SQLite save on uninstall. Do not modify
   `/usr/share/omarchy` or overwrite an existing plugin without an explicit option.
3. Use it first with an isolated save, then validate the packaged plugin and remove
   the current source-linked test harness.
4. Exercise actual QML action processes, quiet mode, right-click petting,
   outside-click dismissal, restart persistence, and one service across monitors.
   Keep command errors separate from stream errors so action feedback persists.
5. Capture/review the final sprite and popup, update this roadmap, run
   `/usr/bin/python -m unittest discover -s tests -v`, and commit the milestone.

The user approved targeting the installed native bar instead of adding Waybar.
Do not ask them to repeat that decision. No need to broaden into v0.2 yet.

## Later milestones

- v0.1 completion: tested native pet, notifications, installation/removal, care
  balancing, documentation, simple save backup/export.
- v0.2: physical petting, personality effects, toys/fetch, training, walks,
  inventory/currency, small room.
- v0.3: compositor/idle context adapters, click-through roaming, window platforms,
  workspace reactions, mouse interaction, fullscreen/lock suppression, music/game cues.
- v0.4: history-influenced evolution, hidden conditions, collectibles, shop, species,
  achievements and additional animations. Classic mode needs deliberate design.
