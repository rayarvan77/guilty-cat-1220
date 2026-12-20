"""A guilty cat, a fallen mug, and a denial nobody believes.

Drawn procedurally with the standard library only: a tiny rasteriser
(rectangles, ellipses, polygons, thick lines) paints the scene into a
1024x1024 buffer, which is then written out as a PNG via zlib/struct.
Deterministic: same pixels, same file, every run.
"""
import math, os, struct, zlib

W = 1024
px = bytearray(W * W * 3)

def put(x, y, c):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x, y, w, h, c):
    for j in range(max(0, y), min(W, y + h)):
        for i in range(max(0, x), min(W, x + w)):
            put(i, j, c)

def ell(cx, cy, rx, ry, c):
    for j in range(cy - ry, cy + ry + 1):
        t = (j - cy) / ry
        if abs(t) <= 1:
            s = int(rx * math.sqrt(1 - t * t))
            rect(cx - s, j, 2 * s + 1, 1, c)

def ring(cx, cy, rx, ry, c, bg, shrink=16):
    ell(cx, cy, rx, ry, c)
    ell(cx, cy, rx - shrink, ry - shrink, bg)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for j in range(min(ys), max(ys) + 1):
        xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if y1 != y2 and min(y1, y2) <= j < max(y1, y2):
                xs.append(x1 + (j - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            rect(int(a), j, int(b - a) + 1, 1, c)

def line(x1, y1, x2, y2, w, c):
    n = max(abs(x2 - x1), abs(y2 - y1), 1)
    for k in range(n + 1):
        ell(int(x1 + (x2 - x1) * k / n), int(y1 + (y2 - y1) * k / n), w, w, c)

def curve(pts, w, c):
    for a, b in zip(pts, pts[1:]):
        line(a[0], a[1], b[0], b[1], w, c)

INK = (74, 44, 32); ORANGE = (244, 150, 62); DARK = (205, 105, 38)
CREAM = (255, 238, 205); PINK = (248, 150, 150); RED = (206, 52, 52)
COFFEE = (92, 52, 28); LATTE = (150, 98, 58); WOOD = (176, 118, 72)

def scene():
    for y in range(W):  # warm kitchen wall, gentle gradient
        rect(0, y, W, 1, (252 - y // 14, 226 - y // 18, 188 - y // 30))
    rect(690, 70, 270, 300, (255, 250, 235))          # window
    rect(706, 86, 238, 268, (174, 216, 232))
    ell(880, 150, 42, 42, (255, 214, 90))
    rect(818, 86, 12, 268, (255, 250, 235)); rect(706, 212, 238, 12, (255, 250, 235))
    rect(60, 300, 250, 16, WOOD)                       # shelf + jars
    for x, c in [(90, RED), (155, (80, 160, 140)), (220, (240, 190, 70))]:
        rect(x, 238, 48, 62, c); rect(x + 6, 226, 36, 14, INK)
    rect(0, 716, W, 308, WOOD)                         # counter
    rect(0, 716, W, 18, (205, 150, 96))
    for y in (790, 870, 950):
        rect(0, y, W, 5, (150, 96, 56))
    # coffee puddle, spreading toward the viewer
    for cx, cy, rx, ry in [(760, 858, 235, 72), (640, 888, 150, 52),
                           (880, 900, 140, 48), (730, 820, 130, 40)]:
        ell(cx, cy, rx, ry, COFFEE)
    ell(720, 848, 120, 26, LATTE); ell(850, 888, 70, 16, LATTE)
    for x, y in [(585, 842), (540, 872), (500, 900)]:  # paw-print trail
        ell(x, y, 20, 15, COFFEE)
        for dx in (-22, 0, 22):
            ell(x + dx, y - 24, 8, 10, COFFEE)
    # tail curling guiltily around toward the scene of the crime
    curve([(520, 820), (640, 850), (720, 815)], 34, ORANGE)
    curve([(600, 842), (615, 812)], 10, DARK); curve([(670, 838), (682, 806)], 10, DARK)
    # body and head, inked outlines first
    ell(385, 665, 218, 238, INK); ell(385, 660, 208, 228, ORANGE)
    ell(385, 712, 128, 150, CREAM)
    poly([(255, 300), (105, 355), (240, 445)], INK)    # flattened ears
    poly([(515, 300), (665, 355), (530, 445)], INK)
    poly([(250, 315), (140, 355), (242, 425)], ORANGE)
    poly([(520, 315), (630, 355), (528, 425)], ORANGE)
    poly([(245, 340), (175, 360), (240, 405)], PINK)
    poly([(525, 340), (595, 360), (530, 405)], PINK)
    ell(385, 415, 192, 182, INK); ell(385, 410, 182, 172, ORANGE)
    for x in (320, 385, 450):                          # forehead stripes
        line(x, 252, x + (x - 385) // 4, 305, 11, DARK)
    for y in (600, 665, 730):                          # flank stripes
        line(205, y, 268, y + 14, 11, DARK); line(565, y, 502, y + 14, 11, DARK)
    # the face: huge side-eye, looking anywhere but at the mug
    for cx in (312, 458):
        ell(cx, 405, 62, 72, INK); ell(cx, 405, 55, 65, (255, 255, 255))
        ell(cx - 30, 392, 24, 34, INK)                 # pupils fleeing left
        ell(cx - 38, 378, 8, 11, (255, 255, 255))
        ell(cx, 348, 58, 26, ORANGE)                   # heavy guilty lids
    line(248, 322, 330, 300, 10, INK); line(522, 322, 440, 300, 10, INK)
    ell(255, 505, 42, 24, PINK); ell(515, 505, 42, 24, PINK)  # blush
    ell(340, 522, 62, 42, CREAM); ell(430, 522, 62, 42, CREAM)  # muzzle
    poly([(362, 498), (408, 498), (385, 526)], (222, 90, 105))  # nose
    curve([(385, 526), (385, 545), (355, 558)], 6, INK)         # wobbly mouth
    curve([(385, 545), (418, 552), (438, 540)], 6, INK)
    for dy in (-18, 0, 18):                            # whiskers
        line(300, 520 + dy, 165, 505 + dy * 2, 4, INK)
        line(470, 520 + dy, 605, 505 + dy * 2, 4, INK)
    # one paw over the mouth, one raised and dripping coffee: red-handed
    ell(300, 585, 58, 44, INK); ell(300, 582, 50, 37, CREAM)
    line(545, 640, 665, 505, 42, ORANGE)
    ell(682, 488, 62, 56, INK); ell(682, 484, 54, 48, CREAM)
    ell(682, 512, 54, 26, COFFEE)                      # coffee-soaked paw
    for x, ln in [(650, 58), (682, 84), (714, 48)]:    # drips
        line(x, 532, x, 532 + ln, 7, COFFEE)
        ell(x, 540 + ln, 11, 15, COFFEE)
    ell(268, 878, 88, 40, INK); ell(268, 874, 80, 34, CREAM)  # seated paws
    ell(492, 878, 88, 40, INK); ell(492, 874, 80, 34, CREAM)
    for x in (240, 268, 296, 464, 492, 520):
        line(x, 852, x, 884, 5, INK)
    # the fallen mug, mouth open toward the puddle
    ring(928, 742, 62, 58, RED, WOOD, 20)              # handle
    poly([(742, 700), (918, 668), (936, 806), (760, 842)], INK)
    poly([(750, 706), (910, 676), (926, 798), (766, 832)], RED)
    poly([(758, 748), (918, 716), (924, 756), (762, 790)], CREAM)
    ell(756, 772, 34, 68, INK); ell(756, 772, 26, 58, COFFEE)  # open mouth
    curve([(830, 690), (852, 730), (838, 766), (862, 800)], 5, INK)  # crack
    for x in (705, 780, 855):                          # soft steam curls
        curve([(x, 655), (x - 14, 622), (x - 20, 592), (x - 4, 562),
               (x + 12, 534), (x + 6, 505)], 6, (250, 246, 240))
    bubble()

FONT = {
    "W": "10001 10001 10001 10101 10101 11011 10001",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "?": "01110 10001 00001 00110 00100 00000 00100",
    " ": "00000 " * 7,
}

def bubble():
    poly([(300, 190), (250, 285), (390, 205)], (255, 255, 255))
    ell(385, 118, 300, 92, INK); ell(385, 114, 290, 84, (255, 255, 255))
    text, scale = "WHAT MUG?", 9
    x = 385 - (len(text) * 6 - 1) * scale // 2
    for ch in text:
        rows = FONT[ch].split()
        for j, row in enumerate(rows):
            for i, bit in enumerate(row):
                if bit == "1":
                    rect(x + i * scale, 82 + j * scale, scale, scale, INK)
        x += 6 * scale

def png():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(W))
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + \
            struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))

def main():
    scene()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
        with open(path, "wb") as handle:
            handle.write(png())
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.png"), "wb") as handle:
            handle.write(png())

if __name__ == "__main__":
    main()
