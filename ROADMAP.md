# Roadmap

Plans, not promises. The order may change as Nema is tested on real Helwan systems.

## Next (1.1)

- Fix whatever the first real-hardware and display-manager tests find.
- Keyboard layout indicator in the tray.
- Brightness keys and a battery notification.
- Start XDG autostart entries (`/etc/xdg/autostart`) so installed apps can join the session.
- Idle screen lock and screen blanking.
- A proper power dialog instead of `xmessage`.

## Later

- `nema-settings`: a small graphical settings tool (wallpaper, theme, keyboard, startup).
- A light theme and an accent colour choice.
- First-login welcome screen.
- Multi-monitor helper.
- Translations (Arabic first) for Nema's own menus and messages.
- Own taskbar/panel components, if IceWM's stop being enough.

## Maintenance

- Regenerate assets with `tools/gen-assets.sh` and `tools/gen-titlebar-glyphs.py`
  when the SVG sources or the title bar height change.
- Re-check theme and preference keys against each new IceWM release.
