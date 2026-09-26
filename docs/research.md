# Environment and architecture research

Inspected 2026-09-25:

- Omarchy `4.0.4-1`; `/usr/bin/python` 3.14.7; Quickshell and Hyprland installed.
- Waybar not found on PATH. User's actual bar is Omarchy's Quickshell shell.
- User approved native bar first, basic Waybar compatibility second.
- Read `/usr/share/omarchy/shell/README.md`, shell plugin registry/facades,
  `Ui/BarWidget.qml`, `Ui/WidgetButton.qml`, `Ui/PopupCard.qml`, media service/widget,
  and the user's weather plugin. Existing patterns informed the integration.
- Plugin root manifest declares bar-widget/service entry points. Third-party plugins
  live in `~/.config/omarchy/plugins/<id>` and get a scoped facade for their own service.
- `PopupCard` supplies native positioning, theme and outside-click behavior.

Primary references:

- [Omarchy shell plugins](https://github.com/omacom/omarchy/blob/quattro/manual/32-shell-plugins.md)
- [Omarchy developer guidance](https://plugins.omarchy.org/develop.html)
- [Omarchy shell architecture](https://github.com/omacom/omarchy/blob/quattro/shell/README.md)
- [Quickshell Process](https://quickshell.org/docs/v0.3.1/types/Quickshell.Io/Process/)
- [Quickshell PopupWindow](https://quickshell.org/docs/v0.3.1/types/Quickshell/PopupWindow/)
- [Hyprland IPC](https://wiki.hypr.land/0.54.0/IPC/)
- [Waybar](https://github.com/Alexays/Waybar)

Reviewed [SLcode777/omagotchi](https://github.com/SLcode777/omagotchi) and
[Higgsfield Omagotchi](https://github.com/higgsfield-ai/omagotchi) descriptions for
architectural context. Separate service/rendering components and native compositor
integration fit this project. No source or assets were copied from those projects.
Hearth uses real elapsed time with offline caps, meaningful care episodes, and a
separate transactional simulation engine to support a richer long-term game.

Decisions:

- Python standard library means no pip bootstrap or GUI framework installation.
- SQLite gives atomic state+history commits and serializes CLI/service writers.
- Short CLI action processes avoid implementing unnecessary RPC infrastructure.
- One shell-owned stream drives background events and feeds snapshots to QML.
- UUID pet IDs and per-pet event rows allow a later multi-pet migration; selection
  currently uses the first pet. No speculative multi-pet UI or infrastructure.
- Future desktop context and behavior modules should consume the domain model and
  events; window geometry and application names should never be stored in care history.
