# Nema Desktop 1.1.0

Nema Desktop is a lightweight, integrated X11 desktop for Helwan Linux. It has its
own session, its own configuration, its own theme and its own tools, and it uses
**IceWM as the window-manager engine** underneath.

Nema Desktop is not a fork of IceWM and does not replace it. IceWM does the window
management; Nema is everything around it: the session launcher, the settings
layout, the look, the helper tools and the integration with Helwan applications.

## Nema Start

Nema Start is Nema's own application menu: a small GTK 3 program (`nema-start`),
not part of IceWM. The **Nema** button at the left of the taskbar opens it.

- Instant search while you type: names, descriptions, keywords. Arabic search
  ignores diacritics and alef variants.
- Favorites (right-click an app), recent apps, and categories.
- Type a sum such as `12*(3+4)` (Arabic digits work too) to get the result;
  Enter copies it.
- Type any command and press Enter to run it.
- Lock, suspend, log out, restart and shut down buttons.
- Full keyboard use: type, Up/Down, Enter, Esc. Right-to-left layout and Arabic
  labels when the language is Arabic.
- Closes when you click outside it or press Esc.

It is kept in memory, hidden, so that it opens instantly (about 45 MB; set
`NEMA_START_RESIDENT=0` in `nema.conf` to start it only on demand).

Open it with the **Nema** button, `Alt+F1`, `Ctrl+Esc` or `Super+Space`.
The classic IceWM menu is still available with `Ctrl+Alt+Esc`, and IceWM's own
Start button (the Nema wordmark) comes back with `TaskBarShowStartMenu=1` in
`~/.config/nema/icewm/preferences`.

## What makes it independent

- **Own session**: `nema-session` is the session entry. It prepares the
  environment, then starts IceWM with a private configuration.
- **Own configuration**: everything lives in `~/.config/nema/`. Nema never reads
  or writes `~/.icewm`, so it does not disturb an existing IceWM setup.
- **Upgrade-safe settings**: your files are never overwritten. If a new default
  differs from your file, it is saved next to it as `<name>.nema-new`.
- **Own look**: the Nema theme (flat dark blue with a teal accent), title bar
  buttons, notification style, lock screen colour and wallpaper. The IceWM Start
  button shows the **Nema** wordmark.
- **Own tools**: `nema-power`, `nema-volume`, `nema-screenshot`, `nema-doctor`,
  `nema-reset`.

## Components

| Component | Role |
| --- | --- |
| IceWM | window manager, taskbar, workspaces |
| Nema Start | application menu (Python + GTK 3) |
| Nemo | file manager and desktop icons |
| Picom | optional compositor |
| Dunst | notifications (Nema style) |
| NetworkManager applet, Volumeicon | tray controls |
| polkit-gnome | password prompts for administrative tasks |
| i3lock | screen lock |
| scrot | screenshots |
| XDGMenuMaker | classic IceWM menu (`Ctrl+Alt+Esc`), generated from installed applications |
| Helwan Terminal, Helwan Compress, HPI | Helwan application shortcuts |

## Install

From this directory, on an Arch/Helwan Linux system:

```bash
makepkg -si
```

This installs the session entry `/usr/share/xsessions/nema-desktop.desktop`, the
tools in `/usr/bin`, the defaults in `/usr/share/nema-desktop/defaults`, the
IceWM theme in `/usr/share/icewm/themes/Nema` and the wallpaper in
`/usr/share/backgrounds/nema`. Nothing is written to `/etc/skel`, and no
system-wide service is enabled.

Log out, choose **Nema Desktop** in the display manager and log in. Your settings
are created in `~/.config/nema` at the first login. This works for new and for
existing accounts alike. Run `nema-doctor` at any time to check the installation.

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Alt+F1`, `Ctrl+Esc`, `Super+Space` | open Nema Start |
| `Ctrl+Alt+Esc` | classic IceWM menu |
| `Super+D` | show the desktop |
| `Ctrl+Alt+T` | Helwan Terminal |
| `Super+E` | Nemo |
| `Ctrl+Alt+L`, `Super+L` | lock the screen |
| `Ctrl+Alt+Delete` | power dialog (lock, log out, suspend, restart, shut down) |
| `Ctrl+Alt+R` | restart IceWM |
| `Print`, `Shift+Print`, `Alt+Print` | screenshot: full screen, selected area, active window |
| Volume keys | volume up, down, mute (with a notification) |
| `Alt+Shift` | switch keyboard layout (English/Arabic by default) |
| `Alt+Tab`, `Ctrl+Alt+Left/Right` | built into IceWM: switch windows and workspaces |

Shortcuts live in `~/.config/nema/icewm/keys`.

## Configuration

| File in `~/.config/nema/` | Purpose |
| --- | --- |
| `nema.conf` | choose which components start, keyboard layouts, screenshot folder |
| `icewm/preferences` | taskbar and window-manager behaviour |
| `icewm/keys`, `icewm/menu`, `icewm/toolbar` | shortcuts, Start menu, quick-launch bar |
| `dunstrc`, `picom.conf` | notification style, compositor |
| `~/.local/state/nema/start.json` | Nema Start favorites and usage (not a settings file) |
| `autostart.d/` | put your own executable scripts here; they run at every login |

Keyboard layouts default to `us,ar` with `Alt+Shift`. If you do not want Nema to
touch your keyboard settings, set `NEMA_KBD_LAYOUTS=""` in `nema.conf`.

To go back to the defaults (your current settings are backed up first):

```bash
nema-reset
```

Logs are in `~/.cache/nema/` (`session.log`, `apps.log`).

## Tools

| Command | What it does |
| --- | --- |
| `nema-start` | Nema Start: `--show`, `--hide`, `--daemon` (keep in memory), `--quit` |
| `nema-session` | starts the session (`--prepare` only creates or updates `~/.config/nema`) |
| `nema-doctor` | checks components, files and the last session log |
| `nema-reset` | backs up and restores the default settings |
| `nema-power` | `lock`, `logout`, `suspend`, `reboot`, `poweroff`, `menu` |
| `nema-screenshot` | `full`, `area` or `window`; saves to `~/Pictures/Screenshots` |
| `nema-volume` | `up`, `down`, `mute` with a notification |

## What has been tested

Tested in a real IceWM 3.4.5 session on a virtual X server: session start,
automatic creation of `~/.config/nema`, the theme, the Start button, title bar
buttons, menus, wallpaper, notifications, the lock screen, screenshots, the power
dialog, a real logout, `nema-reset`, and the settings upgrade flow. The shell
scripts pass `shellcheck`.

Nema Start was tested in the same session: opening from the Nema button and from
the three shortcuts, search, the calculator (including Arabic digits), running
a command, launching an app with Enter, favorites through the context menu,
recent apps, keyboard navigation, closing with Esc and by clicking outside, the
Arabic right-to-left layout, and recovery from a stale control socket.
Measured on the test machine (12 installed apps): about 0.2 s to open when it is
not in memory, under 0.1 s when it is, and about 45 MB resident.

**Not yet verified, please test on a real Helwan installation:**

- login through your display manager, and logout, reboot and a second login
- `nm-applet`, `volumeicon`, `nemo-desktop` and the polkit agent (not available in
  the test environment)
- the English/Arabic keyboard switch (`setxkbmap` could not load layouts in the test
  environment; the generated keymap request was correct)
- volume keys on real audio hardware
- Nema Start with a real application set (the test machine had 12 apps, a real
  installation has hundreds), and its memory use there
- the icons of the Helwan applications and of the power buttons in the Helwan icon theme
- the exact names of the `hel-terminal`, `hel-compress` and `hpi` packages in
  the Helwan repositories (the PKGBUILD depends on them)

## First test checklist

1. Build with `makepkg -si`, preferably in a VM or with a test user first.
2. Confirm **Nema Desktop** appears in the display manager and log in.
3. Run `nema-doctor` in the terminal; everything required should show `[ok]`.
4. Check the taskbar, the Start menu, desktop icons and the tray icons.
5. Open and close Nemo, Helwan Terminal and Helwan Compress.
6. Try the shortcuts, a screenshot, the lock screen and the layout switch.
7. Log out, log in again, then test reboot.
8. If something fails, read `~/.cache/nema/session.log` and `apps.log`.

## Limitations of 1.0.0

- X11 only; there is no Wayland session.
- Window management and the taskbar are IceWM's.
- The power dialog is a plain `xmessage` window.
- The Nema button is a text button of the IceWM toolbar: IceWM cannot show a wide
  wordmark image there.
- Nema Start cannot open on a lone tap of the Super key; use `Super+Space`.
- The default theme is dark only.

See `ROADMAP.md` for what comes next.
