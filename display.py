"""
display.py - Role 8: Rendering & Display
مسؤولية العضو الخاص برسم المشهد بالكامل على الشاشة بالاعتماد على دوال الرسم.
"""
import pygame
import settings
import lines
import circle
import fill

def draw_scene(screen, state):
    """
    مسح الشاشة ورسم جميع عناصر اللعبة (المضرب، الكرة، الطوب، النتيجة، النصوص).

    Args:
        screen (pygame.Surface): سطح نافذة اللعبة الرئيسي.
        state (dict): قاموس حالة اللعبة التي تم الحصول عليها من game_state.
    """
    # مسح الشاشة بلون الخلفية
    screen.fill(settings.BACKGROUND_COLOR)

    # TODO (Role 8): استدعاء دوال الرسم المخصصة:
    # 1. رسم الطوب: تكرار على state['bricks']، ورسم الطوب الحي فقط باستخدام lines.draw_rect أو fill.fill_shape
    # 2. رسم المضرب: رسم المستطيل باستخدام lines.draw_rect ثم تعبئته بواسطة fill.fill_shape
    # 3. رسم الكرة: رسم دائرة الكرة باستخدام circle.draw_circle ثم تعبئتها
    # 4. كتابة النصوص (النتيجة، المحاولات، الفوز والخسارة)

    # ========================================================
    # رسم تجريبي مؤقت (Fallback) لضمان رؤية العناصر في المرحلة الأولى
    # عند اكتمال دوال الرسم المخصصة من الزملاء، يمكن تفعيل استدعاءاتها بدلاً من هذا الرسم المؤقت
    # ========================================================
    _draw_temporary_preview(screen, state)


def _draw_temporary_preview(screen, state):
    """
    رسم تجريبي بسيط باستخدام pygame الافتراضية حتى يرى مطور الهيكل العناصر بوضوح
    دون الاعتماد على دوال زملائه التي لم تُكتب بعد.
    """
    # رسم الطوب الحي
    for brick in state.get('bricks', []):
        if brick.get('alive', True):
            rect = pygame.Rect(int(brick['x']), int(brick['y']), int(brick['w']), int(brick['h']))
            pygame.draw.rect(screen, brick['color'], rect)
            pygame.draw.rect(screen, settings.BLACK, rect, 1)

    # رسم المضرب
    paddle = state.get('paddle', {})
    if paddle:
        p_rect = pygame.Rect(int(paddle['x']), int(paddle['y']), int(paddle['w']), int(paddle['h']))
        pygame.draw.rect(screen, settings.PADDLE_COLOR, p_rect)

    # رسم الكرة
    ball = state.get('ball', {})
    if ball:
        pygame.draw.circle(
            screen,
            settings.BALL_COLOR,
            (int(ball['x']), int(ball['y'])),
            int(ball['r'])
        )
