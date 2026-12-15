# Nema Desktop 1.0.0

Nema Desktop is a lightweight, integrated X11 desktop for Helwan Linux. It has its
own session, its own configuration, its own theme and its own tools, and it uses
**IceWM as the window-manager engine** underneath.

Nema Desktop is not a fork of IceWM and does not replace it. IceWM does the window
management; Nema is everything around it: the session launcher, the settings
layout, the look, the helper tools and the integration with Helwan applications.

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
| Nemo | file manager and desktop icons |
| Picom | optional compositor |
| Dunst | notifications (Nema style) |
| NetworkManager applet, Volumeicon | tray controls |
| polkit-gnome | password prompts for administrative tasks |
| i3lock | screen lock |
| scrot | screenshots |
| XDGMenuMaker | application menu, generated from installed applications |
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

**Not yet verified, please test on a real Helwan installation:**

- login through your display manager, and logout, reboot and a second login
- `nm-applet`, `volumeicon`, `nemo-desktop` and the polkit agent (not available in
  the test environment)
- the English/Arabic keyboard switch (`setxkbmap` could not load layouts in the test
  environment; the generated keymap request was correct)
- volume keys on real audio hardware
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
- The default theme is dark only.

See `ROADMAP.md` for what comes next.
