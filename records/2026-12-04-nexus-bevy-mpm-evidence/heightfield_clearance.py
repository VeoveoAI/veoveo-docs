"""Signed vertical clearance for the 200 by 200 Parry terrain in Heightfield."""

import math


def height(x, z):
    if not (-50 <= x <= 50 and -50 <= z <= 50):
        return None
    # Parry's column is X, row is Z. The last vertex belongs to cell 198.
    column = (x + 50) * (199 / 100)
    row = (z + 50) * (199 / 100)
    j = min(198, math.floor(column))
    i = min(198, math.floor(row))
    u = column - j
    v = row - i

    def vertex(di, dj):
        return 5 * math.sin((i + di) / 10) * math.cos((j + dj) / 10)

    # HeightField::triangles_at uses the p10--p01 diagonal by default.
    if u + v <= 1:
        return (1 - u - v) * vertex(0, 0) + v * vertex(1, 0) + u * vertex(0, 1)
    return (1 - u) * vertex(1, 0) + (u + v - 1) * vertex(1, 1) + (1 - v) * vertex(0, 1)


def measurement(position):
    x, y, z = position
    terrain = height(x, z)
    return None if terrain is None else y - terrain
