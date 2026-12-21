"""Draw the four-qutrit absolutely maximally entangled state as a grid.

    uv run --with pillow python ame-state.py      writes ame-state.webp

The state is the sum of |i, j, i+j, i+2j> over i, j modulo 3, up to normalization. The picture shows its nine terms: i is
the row, j the column, i+j the colour and i+2j the shape. The script checks that any two of the four determine the term.
"""
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageDraw

terms = [(i, j, (i + j) % 3, (i + 2 * j) % 3) for i in range(3) for j in range(3)]
for a, b in combinations(range(4), 2):
    assert len({(t[a], t[b]) for t in terms}) == 9

CELL, OVER = 130, 4
COLOURS = ['#4a76b8', '#c4573f', '#b08a35']
size = 3 * CELL * OVER
image = Image.new('RGBA', (size + 2 * OVER, size + 2 * OVER), (0, 0, 0, 0))
pen = ImageDraw.Draw(image)
for k in range(4):
    at = k * CELL * OVER + OVER
    pen.line([(OVER, at), (size + OVER, at)], fill='#8a877c', width=OVER + 2)
    pen.line([(at, OVER), (at, size + OVER)], fill='#8a877c', width=OVER + 2)
for row, column, colour, shape in terms:
    x, y = ((v + 0.5) * CELL * OVER + OVER for v in (column, row))
    r = 0.27 * CELL * OVER
    if shape == 0:
        pen.ellipse([x - r, y - r, x + r, y + r], fill=COLOURS[colour])
    elif shape == 1:
        r *= 0.9
        pen.rectangle([x - r, y - r, x + r, y + r], fill=COLOURS[colour])
    else:
        r *= 1.2
        pen.polygon([(x, y - r), (x - 0.92 * r, y + 0.66 * r), (x + 0.92 * r, y + 0.66 * r)], fill=COLOURS[colour])
# Weight the colours by the alpha when reducing, so that the edges have no dark fringe.
image = image.convert('RGBa').resize([s // OVER for s in image.size], Image.LANCZOS).convert('RGBA')
image.save(Path(__file__).with_suffix('.webp'), quality=92, method=6)
print(image.size)
