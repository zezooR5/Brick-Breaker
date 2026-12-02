"""
game_state.py - مسؤولية العضو رقم 7 (Game State Management)
مسؤول عن إنشاء وإدارة وتحديث حالة اللعبة بالكامل (النقاط، المحاولات، الفوز والخسارة).
"""

import settings


def new_game():
    """
    إنشاء وتهيئة حالة جديدة للعبة بكامل عناصرها.
    
    المخرجات:
        dict: قاموس يحتوي على:
            - ball: بيانات الكرة (x, y, vx, vy, r)
            - paddle: بيانات المضرب (x, y, w, h, speed)
            - bricks: قائمة بجميع قواميس الطوب
            - score: النقاط الحالية
            - lives: عدد الفرص المتبقية
            - game_over: هل انتهت اللعبة بالخسارة (bool)
            - game_won: هل فاز اللاعب بكسر كل الطوب (bool)
            - paused: هل اللعبة متوقفة مؤقتاً (bool)
    """
    paddle = {
        'x': (settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) / 2.0,
        'y': float(settings.PADDLE_INITIAL_Y),
        'w': settings.PADDLE_WIDTH,
        'h': settings.PADDLE_HEIGHT,
        'speed': settings.PADDLE_SPEED
    }

    ball = {
        'x': settings.SCREEN_WIDTH / 2.0,
        'y': float(settings.PADDLE_INITIAL_Y - settings.BALL_RADIUS - 2),
        'vx': settings.BALL_SPEED_X,
        'vy': settings.BALL_SPEED_Y,
        'r': settings.BALL_RADIUS
    }

    bricks = []
    for row in range(settings.BRICK_ROWS):
        row_color = settings.BRICK_COLORS[row % len(settings.BRICK_COLORS)]
        for col in range(settings.BRICK_COLS):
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

    return {
        'paddle': paddle,
        'ball': ball,
        'bricks': bricks,
        'score': settings.INITIAL_SCORE,
        'lives': settings.INITIAL_LIVES,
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

    # TODO (Role 7): عند اكتمال motion.py و collisions.py يتم استدعاؤهم هنا
    # واستخدام remove_brick(state, brick) و lose_life(state)

    state['game_won'] = is_win(state)
    state['game_over'] = is_lose(state)
    return state
