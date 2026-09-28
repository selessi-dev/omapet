# Development checkpoint — 2026-09-26

## Current state

**v0.1 is not complete.** The core simulation, backup path, self-contained
plugin, native interactions, and isolated care-cycle playtest are validated.
Release packaging and broader real-world playtesting remain. The user approved
continuing with narrowly scoped v0.2 interactions while passive balance
observation continues in the background.
Project: `/home/dante/Work/hearth-pet`. Working name: Hearth Pet.
Plugin ID: `local.hearth-pet`. Public packaging is intentionally deferred; keep
the local namespace until a future publishing decision.

`local.hearth-pet` is enabled as a self-contained user plugin installed from the
worktree with `./hearth-install install --replace --db /tmp/hearth-pet-dog-default-session.sqlite3`.
It stores its fresh default dog at that `/tmp` path, not the normal save path.
The prior passive blob observation remains preserved at
`/tmp/hearth-pet-session-playtest.sqlite3`. The installer backs up the bar layout
before changes and its uninstall path preserves saves. No real pet save has been
created by development tests. No git remote or public release exists. Hearth Pet
remains local-only with no Git remote; the user may choose a reviewed GitHub source
export after local v0.1 completion, but this is not plugin publication.

## Implemented and tested

- Persistent UUID, name, default dog and legacy blob species, age,
  baby/child/adolescent/adult stages.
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
- `hearth-install` installs only the required plugin files, validates through
  Omarchy, checks prerequisites before filesystem changes, backs up layout
  changes, rejects unsafe `--db` paths before filesystem changes, and uninstalls
  without deleting saves.
- `backup DESTINATION` creates an atomic SQLite copy, refuses overwrite, and
  leaves the live save untouched.
- Stream and action errors are separate so a stream snapshot cannot erase failed
  action feedback.
- The native `hearth-pet` IPC target invokes the same QML action process used by
  popup controls; it supports care actions and notification toggling for hotkeys
  or automation.
- Waybar single-record text-face JSON adapter, escaped tooltip text.
- UUID-assigned `curious`, `cozy`, and `bouncy` personalities; existing saves
  retain their persisted personality.
- Default-ball `fetch` action with bounded personality-specific rewards,
  attention recovery/cadence, native IPC, CLI, JSON, popup control, and sprite
  reaction. No inventory, currency, room, or owner score was added.
- Persistent three-session personality-signature trick training. `train` teaches
  Inspect, Snuggle, or Spin, then performs the learned trick; it has no owner
  rank, currency, inventory, or background-rate effect.
- Optional `walk` action with personality-specific wording, bounded companionship
  benefits, a ten-minute cooldown, attention recovery, native IPC, CLI, popup
  control, and dog walking reaction. It adds no location, desktop context,
  inventory, currency, room, or owner-rank state.
- Original code-native dog starter sprite with a compact side profile, raised
  tail, care overlays, and uniform pixel scaling from available bar/popup space.
  Legacy blob saves retain their existing renderer.
- Original farm-dog pixel art with compact 16x16 bar art and a more expressive
  24x24 panel pose: floppy ear, distinct muzzle and nose, separated paws,
  upright tail, and a curled sleeping pose. Both renderers use uniform scaling
  and stay within their own grid during every animation frame.
- Persistent, versioned cosmetic appearance identity for future species: palette
  and pattern use independent UUID-derived weighted rolls. Honey/solid is
  common, cocoa/saddle uncommon, and silver/speckled rare. Existing saves load
  as `classic` without a migration or visual surprise; coats never affect care,
  growth, personality, or rewards.

48 unit/integration tests pass, including concurrent commands, rollback, corrupt
saves, newer schema rejection, offline cap, midnight sleep, missed-call deduplication,
notification claims/delivery, recovery thresholds, offline history ordering, installer
file/save handling/prerequisites/unsafe paths, backup restore/overwrite protection,
full CLI history, optional notification launch/failure isolation, deterministic
personality assignment, fetch behavior/persistence, training/trick state, walk
behavior/persistence, dog animation-driving moods, weighted cosmetic rarity,
legacy-save compatibility, and appearance persistence/rollback safety.

## Runtime-verified in an isolated test harness

- The manifest validates with `omarchy plugin validate` against installed Omarchy.
- The self-contained plugin replaced the source-linked harness and started in the
  live Omarchy shell with only the `/tmp` test save.
- `bar.shell.serviceFor("local.hearth-pet")` supplied data to the bar and popup.
- Sprite, themed popup, and controls rendered in a screenshot; popup summon worked.
- Shell logs after loading contain no Hearth QML/runtime errors.
- CLI wake/feed actions persisted to the isolated database and the stream reflected them.
- `omarchy restart shell` restarted the shell with one service and preserved the
  isolated pet state.
- Native IPC drove the QML process for wake, treat, pet, and quiet mode. The
  resulting action history and notification setting persisted in the isolated save.
- The installed plugin was actually uninstalled and reinstalled; its `/tmp` save
  survived removal intact.
- Treat was clicked in the live popup; its action persisted and feedback remained
  visible after a stream update. Sprite petting, quiet mode, bar right-click
  petting, and outside-click popup dismissal were likewise exercised with a
  temporary Wayland virtual pointer on the one active monitor.
- A deliberately non-executable action command showed a durable error through a
  stream update; a subsequent valid action cleared it.
- The installed plugin created and reopened an isolated SQLite backup.
- Waybar remains a documented CLI compatibility adapter; no configuration is
  shipped because the supported target is Omarchy's native Quickshell bar.
- A real low-urgency notification for an isolated attention call was displayed
  through the installed desktop notification daemon.
- Omarchy 4.0.4-1's manifest validator and `PluginRegistry.qml` were inspected.
  Schema v1 validates core plugin fields but has no dependency declaration or
  resolution semantics, so requirements are documented and installer-checked
  instead of adding invented manifest fields.
- A deterministic isolated care-cycle playtest at daytime exercised sleep,
  hunger, attention, hygiene, and health. Two hours of sleep raised energy from
  30 to 58; feed, pet, clean, and medicine each closed their relevant call.
  Medicine also resolved health while simultaneous hunger and hygiene calls
  remained open, as expected. No balance values were changed from this one pass.
- A live native-service playtest used a separate `/tmp` save and the installed
  `omarchy-shell hearth-pet care` IPC route. Sleep changed live state; feed,
  pet, clean, and medicine persisted actions and closed their seeded hunger,
  attention, hygiene, and health calls. The final state had no open calls.
- That playtest found two immediate-install races in Omarchy's shell registry:
  a newly copied plugin was not yet discoverable by `plugin enable`, and a
  replacement service could retain its old `--db` property. `hearth-install`
  now requests a plugin rescan before enabling and restarts the shell after a
  replacement. Unit coverage verifies both commands; live reinstallation used
  the intended isolated database. Removal preserved that save.
- The installer now rejects unsafe `--db` values before it can remove or copy a
  plugin. Regression coverage verifies failed new and replacement installs leave
  no new files and no existing plugin removal; the live isolated install likewise
  rejected an unsafe replacement while its stream remained intact.
- A fresh normal-session observation is underway at
  `/tmp/hearth-pet-session-playtest.sqlite3`. Its native stream remained alive
  through the first active ten-minute stretch. Its history recorded manual
  sleep/wake, wash, feed, treat, pet, and play actions, and the final manual
  sleep state had 75.7 energy with no open care calls. Ordinary hunger,
  happiness, energy, and cleanliness drift persisted without a premature care
  call. A later native IPC wake persisted, returned the session to the awake
  idle renderer, and was visible in a live screenshot. Longer unattended timing
  and a naturally opened notification remain pending; no balance values were
  changed.
- While sleeping, the sprite's frame timer continued but every rendered frame
  was identical, making the live bar pet appear frozen. The renderer now applies
  a one-cell two-phase sleep bob every 1.05 seconds and retains the blob's normal
  proportions. It was reinstalled against the isolated session; simulation state
  and care behavior are unchanged.
- A further ordinary daytime observation used the installed plugin's fresh
  `/tmp/hearth-pet-session-playtest.sqlite3` save from 17:16 to 18:10 local.
  Its history showed ordinary care actions and no premature natural call. The
  native `omarchy-shell hearth-pet care sleep` route returned `started`; the
  resulting save immediately recorded both `SLEEP` and `ACTION`, reported the
  sleep renderer mood with 77.1 energy and no open calls, and the live bar
  sprite was visible in a fullscreen capture. No balance values were changed.
  A naturally opened care notification and a longer unattended observation are
  still pending.
- An accelerated isolated native-notification check avoided waiting for wall
  time without bypassing simulation or storage boundaries. A new `/tmp` save
  was advanced through 180 explicit one-minute `Store.transact` calls ending at
  the current time; this opened attention naturally. After installing the
  native plugin against that save, its QML stream claimed the call six seconds
  later. Native IPC `care pet` then persisted `CARE_SUCCESS`. A screenshot did
  not catch the transient toast, so this verifies stream claim and recovery,
  not an additional visually confirmed notification. The plugin was restored
  to `/tmp/hearth-pet-session-playtest.sqlite3` afterward.
- A separate accelerated overnight wake check used a new `/tmp` save, a manual
  sleep action eight hours before the present, and 480 explicit one-minute
  `Store.transact` advances. At the current timestamp it persisted `WAKE`, then
  opened attention; the installed QML stream claimed that call seven seconds
  later and rendered the awake attention state in a screenshot. Native IPC
  `care pet` persisted `CARE_SUCCESS`. The toast had expired before capture, so
  the persisted claim, not the screenshot, is delivery evidence. The installed
  plugin was restored to the passive session database. This verifies the full
  accelerated wake/call/recovery path without establishing real-time balance.
- An isolated bouncy-personality fetch check advanced through normal store
  transactions, woke the temporary pet just before its current-time attention
  call, and used native IPC `care fetch`. The QML stream claimed the
  personality-specific call; fetch persisted its action, `CARE_SUCCESS`, and
  the expected happiness, energy, and affection changes. The installed plugin
  was restored to the passive session database afterward.
- An isolated curious-personality training check seeded two valid practice
  sessions in a new `/tmp` save, then used native IPC `care train` for the third.
  It persisted `TRICK_LEARNED`, `inspect`, training `3`, and the trick renderer
  state. The installed plugin was restored to the passive session database.
- The passive session naturally woke, opened attention, then opened hunger later
  while unattended. Each reached exactly one missed episode; the persisted state
  showed hunger at 70.9, attention and hunger calls open, and the live bar in its
  hungry renderer. No notification toast was captured and no balance values were
  changed from this one observation.
- A fresh isolated default-dog save was installed in the native bar. The dog
  rendered without clipping at the bar's available size; the installed plugin
  was restored to the passive blob session afterward. Further dog-art review is
  visual polish, not a simulation change.
- The dog silhouette was refined to a clear side profile with a projecting head,
  sloped neck, muzzle, visible eye, separated paws, and raised tail. A fresh
  isolated dog exercised fetch, trick learning, and sleep through native IPC;
  tail wag, fetch stride, trick wobble, and tucked sleep tail remain inside the
  16x16 uniform-scaling bounds. The installed plugin now runs a clean fresh dog
  session while the passive blob save remains untouched.
- A fresh isolated cozy dog was installed with the walk interaction and received
  native IPC `care walk`. It persisted the `walk` action, renderer mood, cozy
  wording, no open calls, and the expected 14 happiness, -8 energy, +4 hunger,
  -3 cleanliness, and +3 affection change. The installed plugin was restored to
  the active default-dog session afterward. This is interaction evidence, not
  real-time balance evidence.
- A separate `/tmp` dog session exercised the new 24x24 native panel renderer
  through IPC wake, walk, fetch, and sleep. Screenshots confirmed the detailed
  floppy-eared dog, cocoa/saddle coat, fetch prop, and curled sleep pose at
  panel size; the compact bar renderer remained visible. This was a cosmetic
  integration check only. The plugin was restored to the active dog session
  afterward.
- The active dog session has naturally woken and recorded `BIRTH`, `SLEEP`,
  `WAKE`, and offline `RETURN`, with no care actions, open calls, or notification
  claim. Continue observing it through its first natural call before drawing
  balance conclusions.

`qmllint` ran, but standalone lint cannot resolve Omarchy's `qs.Ui` and
`qs.Commons` imports without a shell import context. It also warns about
Quickshell's `QProcess::ExitStatus` type metadata. These results are **not** proof
that the UI works. An initially ambiguous `BarWidget` type was changed to
`Ui.BarWidget` using an explicit import alias.

## Known gaps / edge cases to fix

- No packaged dependency metadata.
- Five-minute-gap detection is an offline heuristic, **not AFK detection**. A running
  stream still accrues ordinary care needs while the user is AFK. Hyprland/idle
  integration is scheduled for v0.3; do not claim otherwise.
- Personality affects interaction wording and fetch outcomes so far; it has no
  effect on background need rates, growth, or other numerical care actions.
- Growth is age-based; history-influenced evolution is not implemented.
- One original dog starter species is available; legacy blob art remains only
  for save compatibility. Fetch uses one default imaginary ball, training
  teaches one signature trick, and walks have no location or desktop context;
  no thirst, inventory, currency, roaming, or death.
- Coat colors and patterns are cosmetic groundwork only. The initial weighted
  pools are intentionally small; future species need art masks rather than a
  new save-field design. Do not retune rarity or add collection mechanics from
  this cosmetic slice.
- Balance values and sleep schedule need real user playtesting and settings later.

## EXACT NEXT TASK

**Continue passive v0.1 observation while validating the completed v0.2 interactions.**

1. Read `AGENTS.md`, this roadmap, and inspect the current installer/README.
2. Leave the installed native plugin on
   `/tmp/hearth-pet-dog-default-session.sqlite3` through its first natural call.
   Record the notification, persisted history, and UI state; do not issue care
   actions or speculative-tune values. The passive blob observation remains
   preserved separately as background balance evidence.
3. The narrow optional `walk` interaction is implemented. Exercise it only on
   a separate `/tmp` save through the native IPC path, then restore the active
   dog session. Keep it free of desktop context, owner ranking, inventory,
   currency, and room state.
4. If a focused desktop regression check is needed, use a separate `/tmp`
   save and explicit minute-by-minute `Store.transact` timestamps. Restore the
   active dog session database immediately after the check, and label its result
   as deterministic integration evidence rather than balance evidence.
5. Keep distribution local. Do not add a Git remote or publish
   `local.hearth-pet`; do not broaden the selected v0.2 slice into inventory,
   currency, or room mechanics. A reviewed GitHub source export is
   an option only after local v0.1 completion.
6. Run `/usr/bin/python -m unittest discover -s tests -v`, validate the plugin,
   and update this roadmap after meaningful observations.

The user approved targeting the installed native bar instead of adding Waybar.
Do not ask them to repeat that decision. Keep v0.2 interactions narrow.

## Later milestones

- v0.1 completion: tested native pet, notifications, installation/removal, care
  balancing, documentation, simple save backup/export.
- v0.2: personality effects, default-ball fetch, signature trick training, and
  an optional walk are complete. Next: deliberate designs for inventory/currency
  and a small room.
- v0.3: compositor/idle context adapters, click-through roaming, window platforms,
  workspace reactions, mouse interaction, fullscreen/lock suppression, music/game cues.
- v0.4: history-influenced evolution, hidden conditions, collectibles, shop, species,
  achievements and additional animations. Classic mode needs deliberate design.
