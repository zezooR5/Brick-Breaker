def fill_shape(surface, x, y, fill_color, border_color):

    width, height = surface.get_size()

    fill_color = tuple(fill_color[:3])
    border_color = tuple(border_color[:3])

    if not (0 <= x < width and 0 <= y < height):
        return

    target_color = surface.get_at((x, y))[:3]

    if target_color == border_color or target_color == fill_color:
        return

    stack = [(x, y)]

    surface.set_at((x, y), fill_color)

    while stack:

        current_x, current_y = stack.pop()

        neighbors = [
            (current_x + 1, current_y),
            (current_x - 1, current_y),
            (current_x, current_y + 1),
            (current_x, current_y - 1),
            (current_x + 1, current_y + 1),
            (current_x - 1, current_y - 1),
            (current_x + 1, current_y - 1),
            (current_x - 1, current_y + 1)
        ]

        for nx, ny in neighbors:

            if 0 <= nx < width and 0 <= ny < height:

                if surface.get_at((nx, ny))[:3] == target_color:

                    surface.set_at((nx, ny), fill_color)
                    stack.append((nx, ny))

