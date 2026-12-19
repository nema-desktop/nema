# Changelog

## Unreleased

- **`nema-settings`**: a Settings app with a search box. Windows, taskbar, appearance (wallpaper,
  desktop icons), keyboard, display (resolution with a safety revert, brightness), sound, network
  (Wi-Fi), startup components, shortcuts and a system check. Changes apply at once.
- **`nema-snap`**: window layouts with `Super+arrows` (halves, maximize, restore), quarters,
  thirds, centre and "move to the other screen"; dragging a window to a screen edge or corner
  snaps it. Windows remember their old size. (The window manager's own tile keys fail when two
  are pressed one after the other, so Nema does the snapping itself.)
- **No dependency on any other desktop environment.** The desktop icons (`nema-desktop-icons`)
  and the password prompt for administrative tasks (`nema-polkit-agent`) are now written for
  Nema; Nemo and polkit-gnome are no longer required, and the network applet is optional.
- **Title bar fixed.** The button images were one frame high and transparent, so each button was
  half drawn on a black block. They are now opaque two-frame images, wide like Windows buttons,
  with hover and pressed looks; the title bar is 30 px high and the borders and corners are
  easier to grab for resizing.
- **Nema-only branding.** Nothing the user sees names the underlying window manager any
  more: the session's desktop name is `Nema`, messages and the system check use neutral
  wording, and the window-manager settings live in `~/.config/nema/wm`. A settings folder
  from an older version is moved there automatically at the next login.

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
- The built-in taskbar is switched off when a component provides the taskbar (not by name).
- `NEMA_DISABLE` replaces the individual `NEMA_*` switches (the old ones still work).
- 17 unit tests for the component manager (`make test`).

## 1.2.0

- **Works with the other Nema projects automatically.** nema-panel is started as soon as it
  is installed (the built-in taskbar is switched off through `prefoverride`; dunst and volumeicon
  are skipped because the panel replaces them). nema-wallpaper restores the wallpaper at
  login. Nema Start is now its own package (`nema-start`), no longer bundled here.
- New **`nema-autostart`**: XDG autostart support for the session, with Nema's own
  components excluded to avoid starting them twice.
- New **`nema-kbd`** and `Super+Space` / `Super+Shift+Space` to switch the keyboard layout.
  `Super+Space` no longer opens Nema Start (use `Alt+F1` or `Ctrl+Esc`).
- **Fixed the default keyboard layouts**: `us,ara`. The old `us,ar` made `setxkbmap` fail,
  so the Arabic layout was never enabled.
- New **`nema-open`**: Files and Terminal buttons prefer nema-files, then the system default; the desktop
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
- The built-in Start button is off by default; the classic menu moves to `Ctrl+Alt+Esc`.
  The Show Desktop and window-list buttons are replaced by `Super+D` and the taskbar.
- `nema-doctor` checks Nema Start and its Python/GTK requirements.
- New dependencies: `python`, `python-gobject`, `gtk3`, `librsvg`.

## 1.0.0

First release.

- Own session launcher `nema-session`, with its own configuration in `~/.config/nema`
  created at the first login for any account.
- Settings are never overwritten on upgrade; changed defaults are saved as `*.nema-new`.
- Nema theme: flat dark blue with a teal accent, own title bar button images,
  Nema wordmark on the Start button, and a default wallpaper.
- Styled notifications (dunst) and a conservative compositor setup (picom).
- Start menu reduced to Nema's own entries plus the built-in Logout submenu.
- Keyboard shortcuts for applications, lock, power dialog, screenshots and volume.
- Tools: `nema-doctor`, `nema-reset`, `nema-power`, `nema-screenshot`, `nema-volume`.
- Polkit authentication agent started with the session.
- English/Arabic keyboard layouts with `Alt+Shift` by default (configurable).
- Startup log in `~/.cache/nema/`; components that are not installed are skipped and logged.
- Only valid preference and theme keys are used (the first prototype contained
  keys that the window manager ignores, and a taskbar colour with an invalid value).
- The Nema icon is installed to `/usr/share/pixmaps` and the icon theme.
