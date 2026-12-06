# Mandelbrot set as ASCII art.
# Each grid point maps to a complex number; points that stay
# bounded after 40 iterations are inside the set and print '#'.
WIDTH, HEIGHT = 80, 30
MAX_ITER = 40
ESCAPE_RADIUS = 2


def inside(cx, cy):
    z = 0j
    for _ in range(MAX_ITER):
        z = z * z + complex(cx, cy)
        if abs(z) >= ESCAPE_RADIUS:
            return False
    return True


# Render row by row, top to bottom.
for row in range(HEIGHT):
    line = ''.join('#' if inside(col / 40 - 2, row / 15 - 1) else ' ' for col in range(WIDTH))
    print(line)
