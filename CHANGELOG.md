# Changelog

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
