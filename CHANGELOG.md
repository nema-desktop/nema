# Changelog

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
