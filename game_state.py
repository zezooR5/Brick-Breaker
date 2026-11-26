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
    # TODO (Role 7): بناء الحالة الابتدائية الكاملة.
    # تم وضع بيانات افتراضية قياسية ليعمل المشروع فوراً دون انهيار.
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
    # TODO (Role 7): دمج دوال motion و collisions مع حالة اللعبة وتحديث النقاط والفرص.
    # السطر التجريبي المؤقت يضمن بقاء المشروع يعمل ريثما يستكمل العضو دوره:
    return state
