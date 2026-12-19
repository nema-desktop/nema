# Roadmap

Plans, not promises. The order may change as Nema is tested on real Helwan systems.

## Next (1.3)

- Fix whatever the first real-hardware and display-manager tests find.
- Brightness keys and a battery notification.
- Nema Start: open on a lone tap of the Super key, reorder favorites, show running
  windows, file search, and a settings page.
- A wide Nema button with the wordmark (needs Nema's own panel, see below).
- Idle screen lock and screen blanking.
- A proper power dialog instead of `xmessage`.

## Later

- `nema-settings`: first version done (windows, taskbar, wallpaper, keyboard, display, sound, network,
  startup, shortcuts). To do: themes and accent colours, power and screen lock settings, default
  applications, a live preview while dragging a window to an edge, and Bluetooth.
- A light theme and an accent colour choice.
- First-login welcome screen.
- Multi-monitor helper.
- Translations (Arabic first) for Nema's own menus and messages.
- Own taskbar/panel components. The built-in toolbar cannot show a wide image button, so a
  Nema panel would give the wordmark Start button, a layout indicator and a tray in one.

## Maintenance

- Regenerate assets with `tools/gen-assets.sh` and `tools/gen-titlebar-glyphs.py`
  when the SVG sources or the title bar height change.
- Re-check theme and preference keys against each new window manager release.
