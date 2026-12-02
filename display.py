"""
display.py - مسؤولية العضو رقم 8 (Rendering & Scene Presentation)
مسؤول عن رسم المشهد كاملاً (الخلفية، الطوب، المضرب، الكرة، والنصوص).
"""

import pygame
import settings
from lines import draw_line, draw_rect, set_pixel
from circle import draw_circle
from fill import fill_shape

# مواقع نجوم ثابتة للخلفية
STARS = [
    (45, 70), (120, 40), (210, 95), (320, 50), (410, 85), (530, 45), (600, 110),
    (75, 180), (165, 220), (275, 160), (390, 210), (495, 175), (585, 240),
    (55, 310), (140, 360), (245, 295), (355, 340), (465, 315), (560, 380),
    (90, 430), (200, 415), (310, 450), (430, 420), (540, 455), (615, 330),
]


def draw_text(screen, text, size, color, cx, cy):
    """رسم نص في منتصف الإحداثيات (cx, cy)."""
    font = pygame.font.SysFont(None, size)
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=(int(cx), int(cy)))
    screen.blit(surface, rect)


def draw_background(screen):
    """رسم خلفية فضائية بسيطة بنجوم وأشكال هندسية."""
    screen.fill((10, 14, 35))

    # نجوم صغيرة
    for sx, sy in STARS:
        set_pixel(screen, sx, sy, settings.COLOR_WHITE)
        set_pixel(screen, sx + 1, sy, settings.COLOR_GRAY)

    # نجوم متقاطعة (أشكال +) بألوان مختلفة
    for cx, cy, col in [
        (150, 130, settings.COLOR_CYAN),
        (490, 290, settings.COLOR_YELLOW),
        (260, 390, settings.COLOR_PURPLE),
        (370, 150, settings.COLOR_CYAN),
        (110, 380, settings.COLOR_YELLOW),
    ]:
        draw_line(screen, cx - 4, cy, cx + 4, cy, col)
        draw_line(screen, cx, cy - 4, cx, cy + 4, col)

    # أشكال معين (Diamonds) صغيرة في الخلفية
    for dx, dy in [(210, 250), (430, 350), (570, 210)]:
        draw_line(screen, dx, dy - 6, dx + 6, dy, (60, 90, 140))
        draw_line(screen, dx + 6, dy, dx, dy + 6, (60, 90, 140))
        draw_line(screen, dx, dy + 6, dx - 6, dy, (60, 90, 140))
        draw_line(screen, dx - 6, dy, dx, dy - 6, (60, 90, 140))

    # كوكب كبير بحلقة في أعلى اليمين
    draw_circle(screen, 540, 110, 26, (40, 60, 120))
    draw_line(screen, 505, 118, 575, 102, settings.COLOR_PURPLE)
    draw_line(screen, 508, 122, 572, 106, (100, 70, 160))

    # قمر/كوكب صغير في اليسار
    draw_circle(screen, 85, 290, 16, (50, 80, 130))
    draw_circle(screen, 80, 286, 4, (30, 50, 90))
    draw_circle(screen, 91, 295, 3, (30, 50, 90))


def draw_bricks(screen, bricks):
    """رسم الطوب النشط بشكل عصري مع إضاءة وحواف دائرية."""
    for brick in bricks:
        if brick.get("alive", True):
            x, y = int(brick["x"]), int(brick["y"])
            w, h = int(brick["w"]), int(brick["h"])
            color = brick.get("color", settings.COLOR_RED)

            pygame.draw.rect(screen, color, (x, y, w, h), border_radius=4)
            # لمعة علوية وإطار أنيق
            draw_line(screen, x + 3, y + 2, x + w - 4, y + 2, settings.COLOR_WHITE)
            pygame.draw.rect(screen, settings.COLOR_WHITE, (x, y, w, h), 1, border_radius=4)


def draw_paddle(screen, paddle):
    """رسم المضرب بشكل عصري بحواف دائرية ولمعة."""
    x, y = int(paddle["x"]), int(paddle["y"])
    w, h = int(paddle["w"]), int(paddle["h"])

    pygame.draw.rect(screen, settings.PADDLE_COLOR, (x, y, w, h), border_radius=7)
    draw_line(screen, x + 8, y + 3, x + w - 9, y + 3, settings.COLOR_CYAN)
    pygame.draw.rect(screen, settings.COLOR_WHITE, (x, y, w, h), 1, border_radius=7)


def draw_ball(screen, ball):
    """رسم الكرة وتعبئتها باستخدام draw_circle و fill_shape."""
    cx, cy, r = int(ball["x"]), int(ball["y"]), int(ball["r"])
    draw_circle(screen, cx, cy, r, settings.BALL_COLOR)
    fill_shape(screen, cx, cy, settings.BALL_COLOR, settings.BALL_COLOR)


def draw_game_over(screen, score):
    """رسم شاشة الخسارة."""
    cx = settings.SCREEN_WIDTH // 2
    cy = settings.SCREEN_HEIGHT // 2
    draw_text(screen, "GAME OVER", 56, settings.COLOR_RED, cx, cy - 40)
    draw_text(screen, f"FINAL SCORE: {score}", 32, settings.COLOR_WHITE, cx, cy + 10)
    draw_text(screen, "PRESS SPACE TO PLAY AGAIN | ESC TO EXIT", 22, settings.COLOR_YELLOW, cx, cy + 60)


def draw_win(screen, score):
    """رسم شاشة الفوز."""
    cx = settings.SCREEN_WIDTH // 2
    cy = settings.SCREEN_HEIGHT // 2
    draw_text(screen, "LEVEL COMPLETE!", 52, settings.COLOR_GREEN, cx, cy - 40)
    draw_text(screen, f"SCORE: {score}", 32, settings.COLOR_WHITE, cx, cy + 10)
    draw_text(screen, "PRESS SPACE FOR NEXT LEVEL | ESC TO EXIT", 22, settings.COLOR_YELLOW, cx, cy + 60)


def draw_scene(screen, state):
    """
    رسم جميع عناصر اللعبة على الشاشة بحسب حالتها الحالية.
    
    المدخلات:
        screen: نافذة العرض الرئيسية (pygame.Surface)
        state: قاموس حالة اللعبة الحالي (المضرب، الكرة، الطوب، النقاط، المحاولات...)
        
    المخرجات:
        None
    """
    draw_background(screen)

    if state.get("game_over", False):
        draw_game_over(screen, state.get("score", 0))
        return

    if state.get("game_won", False):
        draw_win(screen, state.get("score", 0))
        return

    # حدود اللعبة العلوية والجانبية
    w = settings.SCREEN_WIDTH
    h = settings.SCREEN_HEIGHT
    draw_line(screen, 10, 10, w - 10, 10, settings.COLOR_CYAN)
    draw_line(screen, 10, 10, 10, h - 10, settings.COLOR_CYAN)
    draw_line(screen, w - 10, 10, w - 10, h - 10, settings.COLOR_CYAN)

    # الطوب والمضرب والكرة
    draw_bricks(screen, state["bricks"])
    draw_paddle(screen, state["paddle"])
    draw_ball(screen, state["ball"])

    # شريط النقاط والمستوى والفرص
    draw_text(screen, f"SCORE: {state.get('score', 0)}", 26, settings.COLOR_WHITE, 85, 30)
    draw_text(screen, f"LEVEL: {state.get('level', 1)}", 26, settings.COLOR_CYAN, w // 2, 30)
    draw_text(screen, f"LIVES: {state.get('lives', 0)}", 26, settings.COLOR_YELLOW, w - 85, 30)
