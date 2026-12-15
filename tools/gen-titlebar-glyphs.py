#!/usr/bin/env python3
"""Generates the title bar button images of the Nema IceWM theme (XPM, no dependencies).

Output: theme/Nema/{close,maximize,minimize,restore,menuButton}{A,I,O}.xpm
  A = active window, I = inactive window, O = pointer over the button.
Glyphs are drawn on the pixel grid (no anti-aliasing) on a transparent square,
so the button colour (ColorNormalTitleButton) shows through.
Keep SIZE equal to TitleBarHeight in theme/Nema/default.theme.
"""
import os

SIZE = 26                      # TitleBarHeight
G = 10                         # glyph box
OFF = (SIZE - G) // 2          # top-left of the glyph box

TEAL = "#58C2B2"
STATES = {                     # name -> (glyph colour, close-hover colour)
    "A": "#FFFFFF",
    "I": "#8FA3B5",
    "O": TEAL,
}
CLOSE_HOVER = "#FF8A93"


def canvas():
    return [[None] * SIZE for _ in range(SIZE)]


def put(c, x, y, v):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        c[y][x] = v


def glyph_close(c, col):
    for i in range(G):
        for dx in (0, 1):
            put(c, OFF + i + dx - (1 if i == G - 1 else 0), OFF + i, col)
            put(c, OFF + (G - 1 - i) - dx + (1 if i == G - 1 else 0), OFF + i, col)


def glyph_maximize(c, col):
    for x in range(G):
        put(c, OFF + x, OFF, col)
        put(c, OFF + x, OFF + 1, col)            # thick top edge, like a window
        put(c, OFF + x, OFF + G - 1, col)
    for y in range(G):
        put(c, OFF, OFF + y, col)
        put(c, OFF + G - 1, OFF + y, col)


def glyph_minimize(c, col):
    for x in range(G):
        put(c, OFF + x, OFF + G - 2, col)
        put(c, OFF + x, OFF + G - 1, col)


def glyph_restore(c, col):
    # back window: top and right edges only; front window: complete
    for x in range(2, G):
        put(c, OFF + x, OFF, col)
    for y in range(0, 8):
        put(c, OFF + G - 1, OFF + y, col)
    for x in range(0, 8):
        put(c, OFF + x, OFF + 2, col)
        put(c, OFF + x, OFF + 2 + 1, col) if x in (0, 7) else None
        put(c, OFF + x, OFF + G - 1, col)
    for y in range(2, G):
        put(c, OFF, OFF + y, col)
        put(c, OFF + 7, OFF + y, col)


def glyph_menu(c, tile, ink):
    t = 12
    ox = oy = (SIZE - t) // 2
    for y in range(t):
        for x in range(t):
            if (x in (0, t - 1)) and (y in (0, t - 1)):
                continue                          # cut the corners
            put(c, ox + x, oy + y, tile)
    # a 6x6 "N"
    nx, ny = ox + 3, oy + 3
    for i in range(6):
        put(c, nx, ny + i, ink)
        put(c, nx + 5, ny + i, ink)
        put(c, nx + i, ny + i, ink)


def write_xpm(path, name, c):
    colors = sorted({v for row in c for v in row if v})
    sym = {v: chr(ord("a") + i) for i, v in enumerate(colors)}
    lines = ["/* XPM */", f"static char * {name}[] = {{",
             f'"{SIZE} {SIZE} {len(colors) + 1} 1",', '". c None",']
    lines += [f'"{sym[v]} c {v}",' for v in colors]
    for r, row in enumerate(c):
        end = "," if r < SIZE - 1 else ""
        lines.append('"' + "".join(sym[v] if v else "." for v in row) + '"' + end)
    lines.append("};")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def main():
    out = os.path.join(os.path.dirname(__file__), "..", "theme", "Nema")
    glyphs = {"close": glyph_close, "maximize": glyph_maximize,
              "minimize": glyph_minimize, "restore": glyph_restore}
    for state, colour in STATES.items():
        for name, fn in glyphs.items():
            col = CLOSE_HOVER if (name == "close" and state == "O") else colour
            c = canvas()
            fn(c, col)
            write_xpm(os.path.join(out, f"{name}{state}.xpm"), f"nema_{name}{state}", c)
    for state, (tile, ink) in {"A": (TEAL, "#FFFFFF"), "I": ("#46607a", "#8FA3B5")}.items():
        c = canvas()
        glyph_menu(c, tile, ink)
        write_xpm(os.path.join(out, f"menuButton{state}.xpm"), f"nema_menuButton{state}", c)
    print("title bar glyphs regenerated")


if __name__ == "__main__":
    main()
