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
