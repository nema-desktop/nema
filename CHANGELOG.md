# Changelog

## 1.3.1

- **The login screen offers only Nema Desktop.** The icewm package ships its own session file
  (`icewm-session.desktop`), so LightDM, SDDM and GDM listed a plain IceWM session next to Nema.
  New `nema-hide-wm-sessions` marks the IceWM session files `Hidden=true` / `NoDisplay=true`
  (nothing is deleted, `--restore` undoes it exactly), and two pacman hooks run it after
  `icewm` or `nema-desktop` is installed or upgraded, and undo it when Nema is removed.
  Checked against the real liblightdm session list. `nema-doctor` warns when IceWM is still visible.
- `tests/test_sessions.py`: 9 tests for the above (`make test` now runs 26).

## 1.3.0

- **Component model.** The session no longer names any part of the desktop. Parts are
  standard XDG autostart files (with optional `X-Nema-Provides`, `-Priority`, `-Phase` and
  `-Restart` keys); installing a package that ships one is enough for it to start at the next
  login, and nothing in this package has to change. See `docs/COMPONENTS.md`.
- `nema-autostart` is now the component manager: capabilities (one provider each, highest
  priority), phases, a supervisor that restarts components that ask for it (with a back-off),
  `--list`, `--status`, and a status file shown by `nema-doctor`.
- The startup script is a few lines. The built-in parts (authentication agent, notifications,
  compositor, desktop icons, network applet, volume icon, default wallpaper) are components too.
- IceWM's taskbar is switched off when a component provides the taskbar (not by name).
- `NEMA_DISABLE` replaces the individual `NEMA_*` switches (the old ones still work).
- 17 unit tests for the component manager (`make test`).

## 1.2.0

- **Works with the other Nema projects automatically.** nema-panel is started as soon as it
  is installed (IceWM's taskbar is switched off through `prefoverride`; dunst and volumeicon
  are skipped because the panel replaces them). nema-wallpaper restores the wallpaper at
  login. Nema Start is now its own package (`nema-start`), no longer bundled here.
- New **`nema-autostart`**: XDG autostart support for the session, with Nema's own
  components excluded to avoid starting them twice.
- New **`nema-kbd`** and `Super+Space` / `Super+Shift+Space` to switch the keyboard layout.
  `Super+Space` no longer opens Nema Start (use `Alt+F1` or `Ctrl+Esc`).
- **Fixed the default keyboard layouts**: `us,ara`. The old `us,ar` made `setxkbmap` fail,
  so the Arabic layout was never enabled.
- New **`nema-open`**: Files and Terminal buttons prefer nema-files, then Nemo; the desktop
  menu got **Change Wallpaper...**.
- `nema-session --logout` (the panel's session button calls it).
- `nema-doctor` knows the new components; removed the stray screenshot files from the repository.

## 1.1.0

- **Nema Start**: Nema's own application menu (`nema-start`, Python + GTK 3).
  Instant search, favorites, recent apps, categories, calculator, command runner,
  power buttons, full keyboard use, Arabic labels and right-to-left layout.
- It opens from the new **Nema** button (the first button of the taskbar), `Alt+F1`,
  `Ctrl+Esc` and `Super+Space`. It stays in memory, hidden, so that it opens
  instantly; `NEMA_START_RESIDENT=0` makes it start on demand.
- IceWM's own Start button is off by default; the classic menu moves to `Ctrl+Alt+Esc`.
  The Show Desktop and window-list buttons are replaced by `Super+D` and the taskbar.
- `nema-doctor` checks Nema Start and its Python/GTK requirements.
- New dependencies: `python`, `python-gobject`, `gtk3`, `librsvg`.

## 1.0.0

First release.

- Own session launcher `nema-session`, with its own configuration in `~/.config/nema`
  (no `~/.icewm`), created at the first login for any account.
- Settings are never overwritten on upgrade; changed defaults are saved as `*.nema-new`.
- Nema IceWM theme: flat dark blue with a teal accent, own title bar button images,
  Nema wordmark on the Start button, and a default wallpaper.
- Styled notifications (dunst) and a conservative compositor setup (picom).
- Start menu reduced to Nema's own entries plus IceWM's Logout submenu.
- Keyboard shortcuts for applications, lock, power dialog, screenshots and volume.
- Tools: `nema-doctor`, `nema-reset`, `nema-power`, `nema-screenshot`, `nema-volume`.
- Polkit authentication agent started with the session.
- English/Arabic keyboard layouts with `Alt+Shift` by default (configurable).
- Startup log in `~/.cache/nema/`; components that are not installed are skipped and logged.
- Only IceWM 3.x preference and theme keys are used (the first prototype contained
  keys that IceWM 3.x ignores, and a taskbar colour with an invalid value).
- The Nema icon is installed to `/usr/share/pixmaps` and the icon theme.
