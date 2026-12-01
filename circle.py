"""
ball.py - Ball drawing module
Project responsibility: Draw the game ball only.

Required algorithm:
    Midpoint Circle Algorithm

Required functions:
    set_pixel(surface, x, y, color)
    plot_eight(surface, cx, cy, x, y, color)
    draw_circle(surface, cx, cy, r, color)

Integration helper:
    draw_ball(surface, ball)

The ball dictionary used by display.py must contain:
    x: center x-coordinate
    y: center y-coordinate
    r: radius
"""

import pygame
import settings


def set_pixel(surface, x, y, color):
    """
    Draw one pixel if it is within the surface boundaries.

    Checking the boundaries prevents attempts to draw outside the window.
    """
    x = int(x)
    y = int(y)

    if 0 <= x < surface.get_width() and 0 <= y < surface.get_height():
        surface.set_at((x, y), color)


def plot_eight(surface, cx, cy, x, y, color):
    """
    Draw the eight points that are symmetrical in the circle's octants.
    """
    set_pixel(surface, cx + x, cy + y, color)
    set_pixel(surface, cx - x, cy + y, color)
    set_pixel(surface, cx + x, cy - y, color)
    set_pixel(surface, cx - x, cy - y, color)

    set_pixel(surface, cx + y, cy + x, color)
    set_pixel(surface, cx - y, cy + x, color)
    set_pixel(surface, cx + y, cy - x, color)
    set_pixel(surface, cx - y, cy - x, color)


def draw_circle(surface, cx, cy, r, color):
    """
    Draw a circle outline using the Midpoint Circle Algorithm.

    Starts at x = 0 and y = r. The decision parameter determines
    whether the next pixel is directly east or south-east.
    """
    cx = int(cx)
    cy = int(cy)
    r = int(r)

    if r < 0:
        return

    x = 0
    y = r
    decision = 1 - r

    while x <= y:
        plot_eight(surface, cx, cy, x, y, color)

        if decision < 0:
            decision += 2 * x + 3
        else:
            decision += 2 * (x - y) + 5
            y -= 1

        x += 1


def draw_ball(surface, ball):
    """
    Draw the ball using the state dictionary format in display.py.

    Expected format: {'x': center_x, 'y': center_y, 'r': radius}
    If 'r' is not supplied, settings.BALL_RADIUS is used.
    """
    draw_circle(
        surface,
        ball["x"],
        ball["y"],
        ball.get("r", settings.BALL_RADIUS),
        settings.BALL_COLOR
    )


def run_circle_tests():
    """
    Optional visual test for the task:
    - Draw circles with radii 5, 10, and 20.
    - Draw a circle near the window edge to check boundary safety.

    Run this file directly to open the test window.
    This test does not run when the game imports ball.py.
    """
    pygame.init()

    width, height = 500, 300
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Midpoint Circle Algorithm - Ball Tests")

    font = pygame.font.Font(None, 24)
    clock = pygame.time.Clock()

    test_circles = [
        (90, 100, 5),
        (210, 100, 10),
        (350, 100, 20),
        (5, 240, 20),  # Near the left and bottom edges
    ]

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(settings.BACKGROUND_COLOR)

        for cx, cy, radius in test_circles:
            draw_circle(screen, cx, cy, radius, settings.BALL_COLOR)
            label = font.render(f"r = {radius}", True, settings.TEXT_COLOR)
            screen.blit(label, (cx + 25, cy - 10))

        pygame.display.flip()
        clock.tick(settings.FPS)

    pygame.quit()


if __name__ == "__main__":
    run_circle_tests()
