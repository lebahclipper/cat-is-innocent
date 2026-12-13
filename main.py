#!/usr/bin/env python3
"""The Cat Is Innocent -- one flat procedural picture, stdlib only.

A haloed orange cat sits up very straight, eyes wide and looking away,
beside a tipped-over can of blue paint. A trail of blue pawprints runs
from the puddle straight to the cat's one blue paw. No caption needed.
Rendered at 2x and box-downsampled to 1024x1024 for smooth edges.
"""
import math
import os
import struct
import zlib

S = 2            # supersample factor
W = H = 1024 * S
buf = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def span(y, x0, x1, c):
    y = int(y)
    if y < 0 or y >= H:
        return
    x0 = max(0, int(x0)); x1 = min(W - 1, int(x1))
    if x1 < x0:
        return
    i = (y * W + x0) * 3
    buf[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0 * S), int(y1 * S)):
        span(y, x0 * S, x1 * S, c)


def ellipse(cx, cy, rx, ry, c):
    cx, cy, rx, ry = cx * S, cy * S, rx * S, ry * S
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        span(y, cx - dx, cx + dx, c)


def ring(cx, cy, rx, ry, thick, c):
    cx, cy, rx, ry, thick = cx * S, cy * S, rx * S, ry * S, thick * S
    for y in range(int(cy - ry - thick), int(cy + ry + thick) + 1):
        for x in range(int(cx - rx - thick), int(cx + rx + thick) + 1):
            d = math.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
            if abs(d - 1) * min(rx, ry) <= thick / 2:
                put(x, y, c)


def poly(pts, c):
    pts = [(x * S, y * S) for x, y in pts]
    ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            if y0 == y1:
                continue
            if min(y0, y1) <= y < max(y0, y1):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            span(y, a, b, c)


def line(x0, y0, x1, y1, thick, c):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * S))
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, thick / 2, thick / 2, c)


def arc(cx, cy, rx, ry, a0, a1, thick, c):
    steps = 90
    prev = None
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        p = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        if prev:
            line(prev[0], prev[1], p[0], p[1], thick, c)
        prev = p


# palette
WALL = (223, 242, 232); FLOOR = (232, 176, 125); PLANK = (205, 145, 95)
ORANGE = (245, 154, 60); DARK = (214, 110, 35); CREAM = (255, 243, 219)
PINK = (248, 150, 160); BLUE = (35, 95, 220); DBLUE = (20, 60, 160)
GOLD = (250, 200, 40); BLACK = (45, 35, 30); WHITE = (255, 255, 255)
SILVER = (200, 208, 216); GREY = (130, 140, 150)


def pawprint(cx, cy, scale, c=BLUE):
    ellipse(cx, cy, 26 * scale, 20 * scale, c)
    for dx, dy in ((-30, -22), (-10, -32), (12, -32), (32, -20)):
        ellipse(cx + dx * scale, cy + dy * scale, 10 * scale, 13 * scale, c)


def draw():
    rect(0, 0, 1024, 712, WALL)
    rect(0, 712, 1024, 1024, FLOOR)
    for x in range(0, 1025, 170):
        line(x, 712, x - 60, 1024, 5, PLANK)
    line(0, 712, 1024, 712, 6, PLANK)

    # --- evidence: puddle, pawprint trail, tipped can (right side) ---
    ellipse(795, 900, 180, 58, BLUE)
    ellipse(695, 878, 85, 34, BLUE)
    ellipse(845, 935, 130, 38, DBLUE)
    for x, y, r in ((600, 845, 14), (905, 845, 11), (950, 905, 16), (640, 950, 10)):
        ellipse(x, y, r, r * 0.6, BLUE)
    # (the pawprint trail is drawn last, in the foreground, so it reads
    #  clearly across the floor from the puddle to the cat's blue paw)

    # tipped paint can lying on its side, mouth facing the cat
    poly([(770, 700), (945, 745), (925, 905), (750, 860)], SILVER)
    poly([(800, 712), (880, 732), (868, 888), (788, 868)], BLUE)
    ellipse(762, 782, 34, 84, GREY)
    ellipse(758, 782, 26, 72, DBLUE)
    ellipse(754, 782, 18, 58, BLUE)
    line(770, 700, 945, 745, 8, GREY)
    line(750, 860, 925, 905, 8, GREY)
    # paint dripping from the mouth into the puddle
    poly([(742, 830), (768, 838), (760, 905), (738, 900)], BLUE)

    # --- the cat: sitting up very straight, halo, looking away ---
    # tail curled around the left side
    arc(415, 845, 265, 105, 150, 335, 52, ORANGE)
    arc(415, 845, 265, 105, 205, 235, 54, DARK)
    arc(415, 845, 265, 105, 270, 292, 54, DARK)

    ellipse(415, 665, 205, 245, ORANGE)          # body
    ellipse(415, 725, 128, 165, CREAM)           # belly
    for dx in (-185, 185):                        # haunches
        ellipse(415 + dx, 815, 62, 105, ORANGE)

    # ears
    poly([(285, 330), (305, 145), (425, 245)], ORANGE)
    poly([(545, 330), (525, 145), (405, 245)], ORANGE)
    poly([(312, 300), (322, 195), (388, 252)], PINK)
    poly([(518, 300), (508, 195), (442, 252)], PINK)

    ellipse(415, 385, 192, 178, ORANGE)          # head
    ellipse(415, 452, 118, 82, CREAM)            # muzzle area
    for dx in (-62, 0, 62):                       # forehead stripes
        line(415 + dx, 222, 415 + dx, 272, 17, DARK)
    for sx, sy in ((238, 385), (592, 385)):       # cheek stripes
        line(sx, sy, sx + (38 if sx < 415 else -38), sy + 12, 15, DARK)

    # halo, floating just above, slightly tilted by offset rings
    ring(415, 128, 118, 30, 17, GOLD)
    ring(415, 128, 118, 30, 6, (255, 232, 140))

    # wide innocent eyes, pupils glancing up-left, away from the paint
    for cx in (338, 492):
        ellipse(cx, 378, 47, 58, WHITE)
        ellipse(cx - 17, 356, 25, 34, BLACK)
        ellipse(cx - 25, 342, 9, 12, WHITE)
    arc(338, 312, 52, 26, 200, 330, 11, DARK)    # raised brows
    arc(492, 312, 52, 26, 210, 340, 11, DARK)

    poly([(392, 448), (438, 448), (415, 476)], PINK)   # nose
    arc(392, 478, 24, 18, 15, 165, 8, BLACK)           # small mouth
    arc(438, 478, 24, 18, 15, 165, 8, BLACK)
    for dy in (-16, 4, 24):                            # whiskers
        line(300, 452 + dy, 168, 438 + dy * 2, 6, GREY)
        line(530, 452 + dy, 662, 438 + dy * 2, 6, GREY)
    ellipse(282, 462, 34, 20, PINK)                    # blush
    ellipse(548, 462, 34, 20, PINK)

    # front legs pressed neatly together; right paw is BLUE
    ellipse(368, 780, 44, 128, ORANGE)
    ellipse(462, 780, 44, 128, ORANGE)
    ellipse(368, 905, 52, 34, CREAM)
    ellipse(462, 905, 52, 34, BLUE)
    for dx in (-18, 0, 18):
        line(368 + dx, 884, 368 + dx, 902, 6, DARK)
        line(462 + dx, 884, 462 + dx, 902, 6, DBLUE)

    # --- the giveaway: blue pawprints marching from puddle to blue paw ---
    trail = [(668, 952, 1.05), (592, 982, 1.0), (522, 952, 0.95)]
    for x, y, s in trail:
        pawprint(x, y, s)


def write_png(path):
    draw()
    # box-downsample 2x -> 1024x1024
    out = bytearray(1024 * 1024 * 3)
    for y in range(1024):
        r0 = (2 * y) * W * 3
        r1 = (2 * y + 1) * W * 3
        o = y * 1024 * 3
        for x in range(1024):
            a = r0 + 6 * x; b = r1 + 6 * x; j = o + 3 * x
            out[j] = (buf[a] + buf[a + 3] + buf[b] + buf[b + 3]) // 4
            out[j + 1] = (buf[a + 1] + buf[a + 4] + buf[b + 1] + buf[b + 4]) // 4
            out[j + 2] = (buf[a + 2] + buf[a + 5] + buf[b + 2] + buf[b + 5]) // 4
    raw = b"".join(b"\x00" + bytes(out[y * 3072:(y + 1) * 3072])
                   for y in range(1024))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", 1024, 1024, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    targets = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        targets.append(os.path.join(env, "entry.png"))
    targets.append("/output/entry.png")
    done = []
    for t in targets:
        try:
            os.makedirs(os.path.dirname(t), exist_ok=True)
            write_png(t)
            done.append(t)
        except OSError:
            pass
    if not done:
        raise SystemExit("could not write entry.png")


if __name__ == "__main__":
    main()
