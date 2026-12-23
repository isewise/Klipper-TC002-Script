#!/usr/bin/env python3
"""Draw the alert icons and print them for KlipperDashboard.ax.

16x16 animated GIFs in the style of the dashboard's other art. An alert can
only show an image, not the script's own drawing, so the script carries these
as data URLs (stdlib only).

  chamber  CHAMBER READY: the enclosed printer of the HOMING and PRINTING
           screens, warm air rising in it, then the green check
  bed      BED COOL: the bed of the BED HEAT screen turns from orange to
           blue while its heat waves die down, then the green check

  python3 tools/alert_icons.py chamber             print the data URL
  python3 tools/alert_icons.py bed --gif icon.gif  also save the GIF
"""
import argparse
import base64
import struct

import gif

BLACK, RAIL, GLINT, POST, GLASS, PLATE, STAND, BASE, FOOT = (
    0x000000, 0x9AB4C7, 0xD8EBF4, 0x70899E, 0x24394B, 0xB4C8D3, 0x395161, 0x70899D, 0x536C7C)
AIR_LOW, AIR_HIGH, WAVE, WAVE_HOT, WAVE_TIP = 0x3C1A0A, 0x200E06, 0x8A3E1C, 0xFA823B, 0xFFD07A
CHECK, CHECK_LIGHT = 0x5DF5AD, 0xD9FFE8
CHAMBER_PALETTE = [BLACK, RAIL, GLINT, POST, GLASS, PLATE, STAND, BASE, FOOT,
                   AIR_LOW, AIR_HIGH, WAVE, WAVE_HOT, WAVE_TIP, CHECK, CHECK_LIGHT]
# The check of the HOMING screen, larger: two pixels thick, one column each.
TICK = [(4, 6), (5, 7), (6, 8), (7, 7), (8, 6), (9, 5), (10, 4), (11, 3)]

SURFACE, LEG, HEATER, WARM, BED_WAVE, SOOT = 0xB6C9D7, 0x8A9BAC, 0xF9853C, 0xB34E28, 0x6A3322, 0x665347
TEPID, COOL, COOL_DIM, COOL_BASE = 0x6E5A78, 0x66C8FF, 0x2A6E9E, 0x3A4F63
BED_PALETTE = [BLACK, SURFACE, LEG, HEATER, WARM, BED_WAVE, SOOT, WAVE_HOT, WAVE_TIP,
               TEPID, COOL, COOL_DIM, COOL_BASE, CHECK, CHECK_LIGHT]


def canvas():
    px = [BLACK] * 256

    def rect(x, y, w, h, ink):
        for yy in range(y, y + h):
            px[yy * 16 + x:yy * 16 + x + w] = [ink] * w
    return px, rect


def check(rect, tick, dy=0):
    """The first tick columns of the green check."""
    for i, (x, y) in enumerate(TICK[:tick]):
        rect(x, y + dy, 1, 2, CHECK_LIGHT if i == 2 else CHECK)


def chamber_frame(step, tick=0):
    """step: how far the warm air has risen; tick: columns of the check shown."""
    px, rect = canvas()

    rect(2, 2, 12, 5, AIR_HIGH)
    rect(2, 7, 12, 5, AIR_LOW)
    rect(1, 0, 14, 1, RAIL)
    rect(2, 0, 1, 1, GLINT)
    rect(1, 1, 1, 12, POST)
    rect(14, 1, 1, 12, POST)
    rect(2, 1, 12, 1, GLASS)
    rect(2, 12, 12, 1, PLATE)
    rect(2, 13, 12, 1, STAND)
    rect(1, 14, 14, 1, BASE)
    rect(4, 13, 1, 1, FOOT)
    rect(11, 13, 1, 1, FOOT)
    if not tick:
        for n in range(3):
            def bend(y):
                return 3 + n * 4 + (1 if y % 4 in (0, 1) else 0)
            for y in range(3, 11):
                rect(bend(y), y, 1, 1, WAVE)
            tip = 10 - (step + n * 3) % 8
            rect(bend(tip), tip, 1, 1, WAVE_TIP)
            if tip < 10:
                rect(bend(tip + 1), tip + 1, 1, 1, WAVE_HOT)
    check(rect, tick)
    return px


def bed_frame(step, heat, tick=0):
    """step: moves the heat waves; heat: 8 (hot) to -2 (cold), the bed cools
    from its edges inwards; tick: columns of the check shown."""
    px, rect = canvas()
    rect(1, 11, 14, 1, SURFACE)
    for x in range(2, 14):
        left = heat - abs(x - 7.5)   # the heat left in this column
        rect(x, 12, 1, 1, HEATER if left > 1 else WARM if left > 0 else TEPID if left > -1 else COOL)
        if 3 <= x <= 12:
            rect(x, 13, 1, 1, SOOT if left > 0 else COOL_BASE)
            rect(x, 10, 1, 1, WARM if left > 2 else BED_WAVE if left > 0 else BLACK if left > -1 else COOL_DIM)
    rect(3, 14, 1, 1, LEG)
    rect(12, 14, 1, 1, LEG)
    if not tick:
        for n in range(3):
            def bend(y):
                return 3 + n * 4 + (1 if y % 3 == 0 else 0)
            # The middle wave stands over the warmest part and goes last.
            top = 9 - min(7, int(heat + (1 if n == 1 else -1)))
            for y in range(top, 10):
                rect(bend(y), y, 1, 1, BED_WAVE)
            tip = 9 - (step + n * 2) % 7
            if tip >= top:
                rect(bend(tip), tip, 1, 1, WAVE_TIP if heat > 3 else WAVE_HOT)
                if tip < 9:
                    rect(bend(tip + 1), tip + 1, 1, 1, WAVE_HOT if heat > 3 else WARM)
    check(rect, tick, -1)
    return px


def chamber_frames():
    """(pixels, hundredths of a second) for each frame."""
    return ([(chamber_frame(s), 13) for s in range(8)]
            + [(chamber_frame(0, 3), 8), (chamber_frame(0, 6), 8), (chamber_frame(0, 8), 160)])


def bed_frames():
    cooling = [8, 8, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1, -2]
    return ([(bed_frame(s, heat), 13) for s, heat in enumerate(cooling)]
            + [(bed_frame(0, -2, 3), 8), (bed_frame(0, -2, 6), 8), (bed_frame(0, -2, 8), 160)])


ICONS = {"chamber": (CHAMBER_PALETTE, chamber_frames), "bed": (BED_PALETTE, bed_frames)}


def build(name):
    """The icon as a GIF file, and its frames."""
    palette, draw = ICONS[name]
    frames = draw()
    out = bytearray(b"GIF89a" + struct.pack("<HHBBB", 16, 16, 0xF3, 0, 0))
    for c in palette + [BLACK] * (16 - len(palette)):
        out += bytes([c >> 16, c >> 8 & 255, c & 255])
    out += b"\x21\xFF\x0BNETSCAPE2.0\x03\x01\x00\x00\x00"
    for px, wait in frames:
        out += struct.pack("<BBBBHBB", 0x21, 0xF9, 4, 4, wait, 0, 0)
        out += struct.pack("<BHHHHB", 0x2C, 0, 0, 16, 16, 0)
        out += bytes([4]) + gif._lzw(bytes(palette.index(p) for p in px), 4)
    return bytes(out + b"\x3B"), frames


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("icon", choices=sorted(ICONS))
    ap.add_argument("--gif", help="also save the GIF here")
    a = ap.parse_args()
    data, _ = build(a.icon)
    if a.gif:
        with open(a.gif, "wb") as f:
            f.write(data)
    print("data:image/gif;base64," + base64.b64encode(data).decode())


if __name__ == "__main__":
    main()
