"""
game_state.py - Role 7: Game State Management
مسؤولية العضو الخاص بإدارة حالة اللعبة، بدء لعبة جديدة، وتحديث المنطق كاملاً.
"""
import settings
import motion
import collisions

def new_game():
    """
    تهيئة وإنشاء حالة لعبة جديدة بجميع عناصرها الافتراضية.

    Returns:
        dict: قاموس يحتوي على الحالة الكاملة:
              - 'paddle': بيانات المضرب
              - 'ball': بيانات الكرة
              - 'bricks': قائمة بقواميس الطوب
              - 'score': النتيجة الحالية
              - 'lives': عدد المحاولات المتبقية
              - 'game_over': هل خسرت اللعبة
              - 'won': هل فزت بتدمير كل الطوب
    """
    # إنشاء بيانات المضرب الافتراضية
    paddle = {
        'x': float((settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) // 2),
        'y': float(settings.PADDLE_START_Y),
        'w': settings.PADDLE_WIDTH,
        'h': settings.PADDLE_HEIGHT,
        'speed': settings.PADDLE_SPEED
    }

    # إنشاء بيانات الكرة الافتراضية
    ball = {
        'x': float(settings.SCREEN_WIDTH // 2),
        'y': float(settings.PADDLE_START_Y - settings.BALL_RADIUS - 2),
        'vx': settings.BALL_SPEED_X,
        'vy': settings.BALL_SPEED_Y,
        'r': settings.BALL_RADIUS
    }

    # إنشاء شبكة الطوب
    bricks = []
    for r in range(settings.BRICK_ROWS):
        row_color = settings.BRICK_ROW_COLORS[r % len(settings.BRICK_ROW_COLORS)]
        for c in range(settings.BRICK_COLS):
            bx = settings.BRICK_OFFSET_LEFT + c * (settings.BRICK_WIDTH + settings.BRICK_GAP)
            by = settings.BRICK_OFFSET_TOP + r * (settings.BRICK_HEIGHT + settings.BRICK_GAP)
            bricks.append({
                'x': float(bx),
                'y': float(by),
                'w': settings.BRICK_WIDTH,
                'h': settings.BRICK_HEIGHT,
                'alive': True,
                'color': row_color
            })

    return {
        'paddle': paddle,
        'ball': ball,
        'bricks': bricks,
        'score': 0,
        'lives': 3,
        'game_over': False,
        'won': False
    }


def update(state, direction, dt):
    """
    تحديث منطق اللعبة بالكامل لإطار واحد (Frame):
    - تحريك المضرب والكرة (باستدعاء motion).
    - فحص التصادمات مع الجدران والمضرب والطوب (باستدعاء collisions).
    - فحص شروط الفوز والخسارة وتحديث النتيجة.

    Args:
        state (dict): قاموس حالة اللعبة.
        direction (int): اتجاه حركة المضرب من اللاعب (-1, 0, 1).
        dt (float): الفارق الزمني بالثواني.
    """
    if state['game_over'] or state['won']:
        return

    # TODO (Role 7): التكامل مع motion و collisions لتحديث الكائنات:
    # 1. motion.move_paddle(state['paddle'], direction, dt, settings.SCREEN_WIDTH)
    # 2. motion.move_ball(state['ball'], dt)
    # 3. collisions.hit_wall(state['ball'], settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
    # 4. collisions.hit_paddle(state['ball'], state['paddle'])
    # 5. for brick in state['bricks']: collisions.hit_brick(...)
    # 6. فحص حالة الفوز عند انتهاء الطوب، أو الخسارة عند فقدان المحاولات
    pass
