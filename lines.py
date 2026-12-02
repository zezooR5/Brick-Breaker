def _ints(*vals):
    """round each value to the nearest int (ball coordinates are floats)"""
    return tuple(int(round(v)) for v in vals)


def set_pixel(surface, x, y, color):
    """Color one pixel, ignoring points outside the surface."""
    x, y = _ints(x, y)
    if 0 <= x < surface.get_width() and 0 <= y < surface.get_height():
        surface.set_at((x, y), color)


def draw_line(surface, x0, y0, x1, y1, color):
    """Bresenham line, all 8 directions, integers only."""
    x0, y0, x1, y1 = _ints(x0, y0, x1, y1)
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x1 > x0 else -1
    sy = 1 if y1 > y0 else -1
    err = dx - dy
    while True:
        set_pixel(surface, x0, y0, color)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:      # step in x
            err -= dy
            x0 += sx
        if e2 < dx:       # step in y
            err += dx
            y0 += sy


def draw_rect(surface, x, y, w, h, color):
    """Rectangle outline made of 4 lines."""
    x, y, w, h = _ints(x, y, w, h)
    if w <= 0 or h <= 0:
        return
    x2, y2 = x + w - 1, y + h - 1
    draw_line(surface, x, y, x2, y, color)
    draw_line(surface, x, y2, x2, y2, color)
    draw_line(surface, x, y, x, y2, color)
    draw_line(surface, x2, y, x2, y2, color)


def fill_rect_lines(surface, x, y, w, h, color):
    """Filled rectangle: one horizontal line per row."""
    x, y, w, h = _ints(x, y, w, h)
    if w <= 0 or h <= 0:
        return
    for row in range(y, y + h):
        draw_line(surface, x, row, x + w - 1, row, color)
