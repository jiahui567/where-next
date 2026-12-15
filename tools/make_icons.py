"""Draw the app icons (a white map pin on teal) as PNGs, using only the standard library.

Run from the project root: python3 tools/make_icons.py
"""
import struct
import zlib

BG = (15, 118, 110)
FG = (255, 255, 255)
SUPERSAMPLE = 3

# Pin geometry in unit coordinates (0..1). It stays inside the centre 60% so the
# maskable icon is not cropped on Android.
HEAD_C = (0.5, 0.42)
HEAD_R = 0.19
HOLE_R = 0.075
TIP = (0.5, 0.80)
BASE_Y = 0.50
BASE_HALF = 0.165


def side(p, a, b):
    return (p[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (p[1] - b[1])


def in_triangle(p, a, b, c):
    d1, d2, d3 = side(p, a, b), side(p, b, c), side(p, c, a)
    neg = d1 < 0 or d2 < 0 or d3 < 0
    pos = d1 > 0 or d2 > 0 or d3 > 0
    return not (neg and pos)


def is_pin(x, y):
    dx, dy = x - HEAD_C[0], y - HEAD_C[1]
    d2 = dx * dx + dy * dy
    if d2 <= HOLE_R * HOLE_R:
        return False
    if d2 <= HEAD_R * HEAD_R:
        return True
    a = (HEAD_C[0] - BASE_HALF, BASE_Y)
    b = (HEAD_C[0] + BASE_HALF, BASE_Y)
    return in_triangle((x, y), a, b, TIP)


def render(size):
    rows = []
    n = SUPERSAMPLE
    step = 1.0 / (size * n)
    for py in range(size):
        row = bytearray([0])
        for px in range(size):
            hits = 0
            for sy in range(n):
                y = (py * n + sy + 0.5) * step
                for sx in range(n):
                    x = (px * n + sx + 0.5) * step
                    if is_pin(x, y):
                        hits += 1
            t = hits / (n * n)
            row += bytes(round(BG[i] + (FG[i] - BG[i]) * t) for i in range(3))
        rows.append(bytes(row))
    return b''.join(rows)


def write_png(path, size):
    def chunk(kind, data):
        body = kind + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(render(size), 9)) + chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    print(f'wrote {path} ({size}x{size})')


if __name__ == '__main__':
    write_png('icon-192.png', 192)
    write_png('icon-512.png', 512)
    write_png('apple-touch-icon.png', 180)
