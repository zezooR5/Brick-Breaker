"""
game_state.py - مسؤولية العضو رقم 7 (Game State Management)
مسؤول عن إنشاء وإدارة وتحديث حالة اللعبة بالكامل (النقاط، المحاولات، الفوز والخسارة).
"""

import settings
from motion import move_ball, move_paddle
from collisions import hit_wall, hit_paddle, hit_brick


def create_bricks(level):
    """إنشاء شبكة الطوب بتصميم مختلف لكل مستوى (Level)."""
    bricks = []
    pattern = ((level - 1) % 3) + 1
    for row in range(settings.BRICK_ROWS):
        row_color = settings.BRICK_COLORS[(row + level - 1) % len(settings.BRICK_COLORS)]
        for col in range(settings.BRICK_COLS):
            # المستوى 1: شبكة كاملة
            # المستوى 2: شكل رقعة الشطرنج (Checkerboard)
            if pattern == 2 and (row + col) % 2 != 0:
                continue
            # المستوى 3: شكل هرمي / قوس
            if pattern == 3 and (col < row or col >= settings.BRICK_COLS - row):
                continue

            bx = settings.BRICK_OFFSET_LEFT + col * (settings.BRICK_WIDTH + settings.BRICK_PADDING)
            by = settings.BRICK_OFFSET_TOP + row * (settings.BRICK_HEIGHT + settings.BRICK_PADDING)
            bricks.append({
                'x': float(bx),
                'y': float(by),
                'w': settings.BRICK_WIDTH,
                'h': settings.BRICK_HEIGHT,
                'color': row_color,
                'alive': True
            })
    return bricks


def new_game(level=1, score=None):
    """
    إنشاء وتهيئة حالة جديدة للعبة بكامل عناصرها.
    """
    paddle = {
        'x': (settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) / 2.0,
        'y': float(settings.PADDLE_INITIAL_Y),
        'w': settings.PADDLE_WIDTH,
        'h': settings.PADDLE_HEIGHT,
        'speed': settings.PADDLE_SPEED
    }

    speed_boost = (level - 1) * 20.0
    ball = {
        'x': settings.SCREEN_WIDTH / 2.0,
        'y': float(settings.PADDLE_INITIAL_Y - settings.BALL_RADIUS - 2),
        'vx': settings.BALL_SPEED_X + speed_boost,
        'vy': settings.BALL_SPEED_Y - speed_boost,
        'r': settings.BALL_RADIUS
    }

    return {
        'paddle': paddle,
        'ball': ball,
        'bricks': create_bricks(level),
        'score': settings.INITIAL_SCORE if score is None else score,
        'lives': settings.INITIAL_LIVES,
        'level': level,
        'game_over': False,
        'game_won': False,
        'paused': False
    }


def remove_brick(state, brick):
    """إزالة طوبة واحدة وزيادة النقاط."""
    if brick['alive']:
        brick['alive'] = False
        state['score'] += settings.POINTS_PER_BRICK


def lose_life(state):
    """إنقاص عدد الفرص بمقدار 1."""
    state['lives'] -= 1


def bricks_left(state):
    """حساب عدد الطوب المتبقي على قيد الحياة."""
    count = 0
    for b in state['bricks']:
        if b['alive']:
            count += 1
    return count


def is_win(state):
    """التحقق من الفوز (عدم وجود طوب متبقي)."""
    return bricks_left(state) == 0


def is_lose(state):
    """التحقق من الخسارة (نفاد الفرص)."""
    return state['lives'] <= 0


def update(state, direction, dt):
    """
    تحديث حالة اللعبة في كل إطار (Frame) بالاعتماد على مدخلات اللاعب والتصادمات.
    
    المدخلات:
        state: قاموس الحالة الحالي للعبة
        direction: اتجاه تحريك المضرب (-1 أو 0 أو +1)
        dt: فرق الوقت بالثواني
        
    المخرجات:
        state: قاموس الحالة بعد التحديث
    """
    if state['paused'] or state['game_over'] or state['game_won']:
        return state

    # 1. تحريك المضرب والكرة
    move_paddle(state['paddle'], direction, dt, settings.SCREEN_WIDTH)
    move_ball(state['ball'], dt)

    # 2. فحص التصادم مع الجدران
    wall = hit_wall(state['ball'], settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
    if wall in ('left', 'right'):
        state['ball']['vx'] *= -1
    elif wall == 'top':
        state['ball']['vy'] *= -1
    elif wall == 'bottom':
        lose_life(state)
        if not is_lose(state):
            state['ball']['x'] = settings.SCREEN_WIDTH / 2.0
            state['ball']['y'] = float(settings.PADDLE_INITIAL_Y - settings.BALL_RADIUS - 2)
            state['ball']['vx'] = settings.BALL_SPEED_X
            state['ball']['vy'] = settings.BALL_SPEED_Y

    # 3. فحص التصادم مع المضرب
    if hit_paddle(state['ball'], state['paddle']):
        state['ball']['vy'] = -abs(state['ball']['vy'])

    # 4. فحص التصادم مع الطوب
    for brick in state['bricks']:
        if brick['alive'] and hit_brick(state['ball'], brick):
            remove_brick(state, brick)
            state['ball']['vy'] *= -1
            break

    state['game_won'] = is_win(state)
    state['game_over'] = is_lose(state)
    return state
