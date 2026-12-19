# Nema Desktop 1.3.0

Nema Desktop is a lightweight X11 desktop for Helwan Linux. This repository is the
**session and the glue**: it starts the components, wires them together and ships the
theme. The components are separate projects that work with each other:

| Project | Role |
| --- | --- |
| **nema** (this one) | session `nema-session`, window manager configuration and theme, helper tools |
| **nema-panel** | taskbar, tray, notifications, volume, keyboard layout, clock |
| **nema-start** | application menu |
| **nema-wallpaper** | wallpaper manager |
| **nema-files** | file manager |
| Window manager | windows, workspaces and title bars (installed automatically as a dependency) |
| `nema-desktop-icons` | desktop icons and the desktop right-click menu (part of this package) |
| `nema-settings` | the Settings app (part of this package) |
| `nema-snap` | window snapping: Super+arrows and dragging to a screen edge (part of this package) |
| `nema-polkit-agent` | the password prompt for administrative tasks (part of this package) |

Nema does not depend on any other desktop environment: nothing from Cinnamon, GNOME, KDE or
Xfce is needed to run it.

## How the pieces work together

The session knows **no component by name**. Every part of the desktop is a *component*: a
standard XDG autostart file shipped by that part's own package. At login `nema-autostart`
starts the installed components in order, keeps the ones that ask for it running, and
lets only one component provide each capability (so the Nema panel replaces the fallback
notification daemon and volume icon by itself, and the built-in taskbar is switched off when a
component provides the taskbar).

**To add a part to the desktop** (file manager, settings manager, anything), its package
ships one component file in `/etc/xdg/autostart`. Nothing in this repository changes, and
nothing has to be rebuilt. See `docs/COMPONENTS.md` for the file format.

```
nema-autostart --list       what starts, and why something does not
nema-autostart --status     what is running (nema-doctor shows it too)
```

Components that exist today: nema-panel, nema-start, nema-wallpaper (and its first-login
default), the authentication agent, the compositor, the desktop icons, the network applet,
and the fallbacks dunst and volumeicon. The right-click **Change Desktop Wallpaper** comes from
the nema-wallpaper package. The Files buttons prefer nema-files when it is installed.

To switch parts off: `NEMA_DISABLE="nema-panel notifications"` in `~/.config/nema/nema.conf`.

## Install

```bash
makepkg -si
```

Install the other projects in any order; the session picks up what is installed at the
next login. Run `nema-doctor` at any time to check everything.

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Alt+F1`, `Ctrl+Esc` | open Nema Start |
| `Alt+Shift` | switch keyboard layout (set up through XKB) |
| `Super+Space`, `Super+Shift+Space` | next / previous keyboard layout |
| `Ctrl+Alt+T`, `Super+E` | terminal, file manager |
| `Ctrl+Alt+L`, `Super+L` | lock the screen |
| `Ctrl+Alt+Delete` | power dialog |
| `Print`, `Shift+Print`, `Alt+Print` | screenshot: screen, area, window |
| Volume keys | volume with a notification |
| `Super+D` | show the desktop |
| `Super+Left` / `Super+Right` | snap the window to the left / right half |
| `Super+Up` / `Super+Down` | maximize / restore the old size (a second `Super+Down` minimizes) |
| `Super+Shift+Up` / `Down` | top / bottom half |
| `Super+Ctrl+Left` / `Right` (add `Shift` for the bottom) | the four quarters |
| `Super+Alt+Left` / `Up` / `Right` | left / middle / right third |
| `Super+C` | centre the window |
| `Super+Shift+Left` / `Right` | move the window to the previous / next screen |
| `Ctrl+Alt+Esc` | classic menu |

Shortcuts live in `~/.config/nema/wm/keys`.

**Dragging:** drop a window on the left or right edge of the screen to give it that half, on a
corner to give it a quarter, on the top edge to maximize it. `Super+Down` brings back the size it
had before.

## Settings

`nema-settings` (Settings in the menu) changes real settings and applies them at once, without
logging out: window focus, snapping, Alt+Tab, the number of workspaces; the taskbar position,
auto-hide and clock; the wallpaper and the desktop icons; keyboard layouts and the switch key;
screen resolution (with a 15-second "keep these settings?" safety), brightness; sound; Wi-Fi
(through NetworkManager); the parts that start with the session; and a list of all shortcuts.
The search box finds a page by what you look for ("wifi", "volume", "resolution").

## Keyboard layouts

The default is English and Arabic: `NEMA_KBD_LAYOUTS="us,ara"` in `nema.conf`. The XKB code of
Arabic is **`ara`**, not `ar` (`ar` makes `setxkbmap` fail; 1.0 and 1.1 had it wrong). The
panel shows the current layout, and you can click, scroll or right-click it. Set
`NEMA_KBD_LAYOUTS=""` to leave your keyboard settings alone.

## Configuration

| File in `~/.config/nema/` | Purpose |
| --- | --- |
| `nema.conf` | which components start, layouts, screenshot folder |
| `wm/preferences`, `keys`, `menu`, `toolbar` | window and menu behaviour |
| `dunstrc`, `picom.conf` | notifications (without the panel), compositor |
| `autostart.d/` | your own executable scripts, run at every login |

Your files are never overwritten; after an upgrade, a changed default is saved next to
yours as `<name>.nema-new`. `nema-reset` backs up and restores the defaults. Logs are in
`~/.cache/nema/`.

## Tools

| Command | What it does |
| --- | --- |
| `nema-session` | starts the session (`--prepare`, `--logout`) |
| `nema-doctor` | checks components, files and the last session log |
| `nema-reset` | backs up and restores the default settings |
| `nema-kbd` | `status`, `next`, `prev`, `set N`: keyboard layout |
| `nema-open` | opens the preferred `files`, `terminal` or `wallpaper` program |
| `nema-autostart` | starts the XDG autostart applications (`--list` shows the decisions) |
| `nema-power` | lock, logout, suspend, reboot, poweroff |
| `nema-screenshot`, `nema-volume` | screenshots, volume keys |

## What has been tested

All of this was run together, as a normal user, in a real session on a virtual X
server, with the real nema-panel, nema-start and nema-wallpaper built from their sources, a
real PulseAudio server (two outputs, two microphones) and the real desktop icons:

- A fresh login starts the panel by itself, hides the built-in taskbar, skips dunst, and the
  panel owns the notification service; Nema Start is kept in memory and restarted by the
  session when it dies. A component added with nothing but a `.desktop` file starts by itself.
- **Sound** (panel popup): volume slider, output device list, microphone slider and mute,
  input device list. Every click was checked against PulseAudio itself (default output and
  input changed, and a playing stream moved with the output; 50% and 25% levels; mute and
  unmute of output and microphone).
- **Keyboard layout**: the indicator follows layout changes made by any program (which is
  what the XKB shortcut does), click, mouse wheel and the right-click list switch, and
  `Super+Space` switches through the window manager and `nema-kbd`.
- **Lock**: a real `i3lock` covers the screen. **Log out**: the real session ends.
  **Suspend, restart, shut down**: the exact `systemctl suspend|reboot|poweroff` call is
  made (recorded by stand-in commands, because the test machine cannot really power off);
  Cancel does nothing; when permission is denied, a dialog explains why.
- Right-click on the desktop shows **Change Desktop Wallpaper** and it opens nema-wallpaper.
- Shell scripts pass `shellcheck`; every key in the preferences and theme was checked against the window manager.

**Not yet verified; please test on a real Helwan installation (a virtual machine is fine):**

- login through the display manager, and a second login after logging out;
- the real effect of suspend (and waking up), restart and shut down;
- the `Alt+Shift` shortcut itself: the test X server could not be driven with synthetic
  Alt+Shift key presses, so only the layout changes it causes were tested;
- sound with PipeWire (`wpctl`-only systems): the device lists then come from `wpctl status`,
  which was not run; with `pipewire-pulse` (the normal setup) `pactl` is used, as tested;
- `nm-applet`, the Helwan applications and nema-files.

## Limitations

- X11 only. Window management is built in.
- Nema Start in memory uses about 100 MB RSS (about 25 MB private, the rest shared GTK
  libraries); set `NEMA_START_RESIDENT=0` to start it on demand.
- The light theme does not exist yet.

See `ROADMAP.md`.
