# Hearth development

Read `ROADMAP.md` first. It contains verified status, known gaps, and the exact next task.

- Build iteratively. The pet should feel alive; keep numeric needs under the experience.
- Python standard library + SQLite for simulation/state; native Omarchy QML for UI.
- Keep simulation free of GUI/Hyprland calls. Supply timestamps explicitly in tests.
- All writes/actions go through the store's transaction boundary; never rewrite saves
  on errors. Never introduce an owner-score UI.
- Keep art separate from the engine. Placeholder assets are original code-native art.
- Use `/usr/bin/python` on this machine to avoid mise environment differences.
- Test with temporary databases or `--db`; don't mutate the user's real pet for tests.
- Run `/usr/bin/python -m unittest discover -s tests -v` after simulation/store changes.
- Desktop edits require reading the available Omarchy skill and its plugin guide.
  `/usr/share/omarchy` is reference-only. Use supported user plugin/config paths.
- User approved native Quickshell bar as primary; Waybar is a compatibility target.
- No subagent delegation requested. Keep the work in this agent unless user asks.
- Update ROADMAP.md at meaningful checkpoints; distinguish runtime verified from scaffolded.
- Keep distribution local-only: do not add a Git remote, push, or publish the
  plugin. After local v0.1 completion, GitHub source sharing is an option only
  after reviewing history and files for private machine data.

## Current handoff

- The installed plugin intentionally runs the fresh default-dog session at
  `/tmp/hearth-pet-dog-default-session.sqlite3`. The passive blob observation
  remains preserved at `/tmp/hearth-pet-session-playtest.sqlite3`; do not
  replace it or issue care actions unless conducting a separately documented
  isolated test.
- A fast-forwarded desktop notification test must use a new `/tmp` database,
  advance only through `Store.transact` with explicit one-minute timestamps,
  and restore the active dog database through `./hearth-install install --replace
  --db /tmp/hearth-pet-dog-default-session.sqlite3` afterward.
- The complete accelerated wake path is verified: an eight-hour manual sleep
  reached `WAKE`, opened attention at the current timestamp, was claimed by the
  native stream, and was resolved through native IPC. Treat this as integration
  evidence, not real-world balance evidence.
- v0.2 now includes UUID-assigned `curious`, `cozy`, and `bouncy` personalities
  plus the default-ball `fetch` action. Personality changes interaction wording
  and fetch outcomes only; do not add inventory, currency, room state, or an
  owner score as part of this slice.
- Three cooldown-spaced `train` actions teach the personality-signature Inspect,
  Snuggle, or Spin trick. Training persists pet progression only; it must never
  become an owner rank, score, currency source, or inventory system.
- New pets default to the original code-native `dog` species. The legacy `blob`
  species remains supported for persisted saves. The sprite uses 16x16 compact
  bar art and 24x24 detailed panel art with uniform available-space scaling;
  keep future art inside its selected grid and never stretch it non-uniformly.
- The next runtime observation is the dog session reaching its first natural
  call: record its notification, persisted history, and UI state. Do not tune
  balance from a single observation. At the last non-care status check, Biscuit
  was an awake bouncy baby dog with `BIRTH`, `SLEEP`, `WAKE`, and `RETURN` in
  history, no open calls, and no notification claim; leave the database untouched
  until that observation.
- The optional `walk` action is transactional and expressive, with bounded
  companionship benefits and small energy, hunger, and cleanliness costs. It
  has no desktop-context integration, owner ranking, inventory, currency, or
  room mechanics.
