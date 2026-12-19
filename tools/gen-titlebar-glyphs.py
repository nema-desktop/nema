#!/usr/bin/env python3
"""Generates the title bar button images of the Nema theme (XPM, no dependencies).

Output: theme/Nema/{close,maximize,minimize,restore,menuButton}{A,I,O}.xpm
  A = active window, I = inactive window, O = pointer over the button.

How the window manager reads them (this is what broke the first version):
  * every image holds TWO frames stacked vertically: the upper one is the normal button, the
    lower one the pressed button. Only the upper half is drawn, so an image that is one frame
    high shows half a button and a black rectangle below it;
  * the button is as wide as the image, so buttons may be wider than they are tall;
  * the images must be opaque: transparent pixels are drawn black.
Keep HEIGHT equal to TitleBarHeight in theme/Nema/default.theme.
"""
import os

HEIGHT = int(os.environ.get("NEMA_TB_SIZE", 30))   # TitleBarHeight
WIDTH = 46                                          # width of close / maximize / minimize
G = 10                                              # glyph box (square)

WHITE = "#FFFFFF"
MUTED = "#8FA3B5"
# background of the button: (normal, pressed) per state
BG = {
    "A": ("#2c4a66", "#223a50"),     # active window
    "I": ("#1d2a39", "#17222e"),     # inactive window
    "O": ("#3d6584", "#2f5272"),     # pointer over
}
CLOSE_OVER = ("#C42B1C", "#9E2216")
GLYPH = {"A": WHITE, "I": MUTED, "O": WHITE}
TEAL = "#58C2B2"


def frame(w, h, bg):
    return [[bg] * w for _ in range(h)]


def put(c, x, y, v):
    if 0 <= y < len(c) and 0 <= x < len(c[0]):
        c[y][x] = v


def origin(c):
    return (len(c[0]) - G) // 2, (len(c) - G) // 2


def glyph_close(c, col):
    ox, oy = origin(c)
    for i in range(G):
        put(c, ox + i, oy + i, col)
        put(c, ox + G - 1 - i, oy + i, col)


def glyph_maximize(c, col):
    ox, oy = origin(c)
    for i in range(G):
        for (x, y) in ((i, 0), (i, G - 1), (0, i), (G - 1, i)):
            put(c, ox + x, oy + y, col)


def glyph_minimize(c, col):
    ox, oy = origin(c)
    for x in range(G):
        put(c, ox + x, oy + G // 2, col)


def glyph_restore(c, col):
    ox, oy = origin(c)
    s = G - 2                                   # front window size
    for i in range(s):                          # front window, lower left
        for (x, y) in ((i, 2), (i, G - 1), (0, 2 + i), (s - 1, 2 + i)):
            put(c, ox + x, oy + y, col)
    for x in range(2, G):                       # back window: top and right edges
        put(c, ox + x, oy, col)
    for y in range(0, s):
        put(c, ox + G - 1, oy + y, col)
    put(c, ox + 2, oy + 1, col)


def glyph_menu(c, tile, ink):
    t = 14
    ox, oy = (len(c[0]) - t) // 2, (len(c) - t) // 2
    for y in range(t):
        for x in range(t):
            if x in (0, t - 1) and y in (0, t - 1):
                continue                                   # cut the corners
            put(c, ox + x, oy + y, tile)
    nx, ny = ox + 4, oy + 4                                # a 6x6 "N"
    for i in range(6):
        put(c, nx, ny + i, ink)
        put(c, nx + 5, ny + i, ink)
        put(c, nx + i, ny + i, ink)


def write_xpm(path, name, rows):
    colours = sorted({v for row in rows for v in row})
    sym = {v: chr(ord("a") + i) for i, v in enumerate(colours)}
    h, w = len(rows), len(rows[0])
    lines = ["/* XPM */", f"static char * {name}[] = {{", f'"{w} {h} {len(colours)} 1",']
    lines += [f'"{sym[v]} c {v}",' for v in colours]
    for r, row in enumerate(rows):
        end = "," if r < h - 1 else ""
        lines.append('"' + "".join(sym[v] for v in row) + '"' + end)
    lines.append("};")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def two_frames(w, h, bgs, draw):
    rows = []
    for bg in bgs:                       # upper frame: normal, lower frame: pressed
        c = frame(w, h, bg)
        draw(c)
        rows += c
    return rows


def main():
    out = os.environ.get("NEMA_TB_OUT") or os.path.join(os.path.dirname(__file__), "..", "theme", "Nema")
    glyphs = {"close": glyph_close, "maximize": glyph_maximize,
              "minimize": glyph_minimize, "restore": glyph_restore}
    for state in "AIO":
        for name, fn in glyphs.items():
            bgs = CLOSE_OVER if (name == "close" and state == "O") else BG[state]
            rows = two_frames(WIDTH, HEIGHT, bgs, lambda c, fn=fn, s=state: fn(c, GLYPH[s]))
            write_xpm(os.path.join(out, f"{name}{state}.xpm"), f"nema_{name}{state}", rows)
    for state, (tile, ink) in {"A": (TEAL, WHITE), "I": ("#46607a", MUTED)}.items():
        rows = two_frames(HEIGHT, HEIGHT, BG[state], lambda c, t=tile, i=ink: glyph_menu(c, t, i))
        write_xpm(os.path.join(out, f"menuButton{state}.xpm"), f"nema_menuButton{state}", rows)
    print("title bar glyphs regenerated")


if __name__ == "__main__":
    main()
