"""
settings.py - الإعدادات والثوابت المشتركة للعبة Brick Breaker.
يتم استيراد هذه الثوابت في جميع ملفات المشروع لضمان توحيد الأبعاد والألوان.
"""

# ==========================================
# 1. إعدادات الشاشة ومعدل الإطارات (Display & FPS)
# ==========================================
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60

# ==========================================
# 2. الألوان الأساسية بنظام (R, G, B) - القيم من 0 إلى 255
# ==========================================
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (128, 128, 128)
COLOR_RED = (239, 68, 68)
COLOR_GREEN = (34, 197, 94)
COLOR_BLUE = (59, 130, 246)
COLOR_YELLOW = (234, 179, 8)
COLOR_ORANGE = (249, 115, 22)
COLOR_CYAN = (6, 182, 212)
COLOR_PURPLE = (168, 85, 247)

# ألوان عناصر اللعبة المحددة
BACKGROUND_COLOR = COLOR_BLACK
PADDLE_COLOR = COLOR_BLUE
BALL_COLOR = COLOR_WHITE
TEXT_COLOR = COLOR_WHITE

# قائمة بألوان الطوب لتنويع ألوان الصفوف
BRICK_COLORS = [
    COLOR_RED,
    COLOR_ORANGE,
    COLOR_YELLOW,
    COLOR_GREEN,
    COLOR_CYAN,
    COLOR_PURPLE
]

# ==========================================
# 3. إعدادات المضرب (Paddle Settings)
# ==========================================
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 15
PADDLE_SPEED = 400.0  # السرعة بالبكسل لكل ثانية
PADDLE_INITIAL_Y = SCREEN_HEIGHT - 40  # يرتفع 40 بكسل عن قاع الشاشة

# ==========================================
# 4. إعدادات الكرة (Ball Settings)
# ==========================================
BALL_RADIUS = 8
BALL_SPEED_X = 220.0  # السرعة الابتدائية الأفقية
BALL_SPEED_Y = -260.0  # السرعة الابتدائية الرأسية (سالبة لتنطلق لأعلى)

# ==========================================
# 5. إعدادات الطوب والشبكة (Brick & Grid Settings)
# ==========================================
BRICK_ROWS = 5
BRICK_COLS = 8
BRICK_WIDTH = 64
BRICK_HEIGHT = 20
BRICK_PADDING = 8     # المسافة بين كل طوبة وأخرى
BRICK_OFFSET_TOP = 60 # مسافة البداية من أعلى الشاشة
# مسافة البداية من اليسار ليتم توسيط شبكة الطوب داخل الشاشة
BRICK_OFFSET_LEFT = (SCREEN_WIDTH - (BRICK_COLS * BRICK_WIDTH + (BRICK_COLS - 1) * BRICK_PADDING)) // 2

# ==========================================
# 6. إعدادات حالة اللعبة (Game State Settings)
# ==========================================
INITIAL_LIVES = 3
INITIAL_SCORE = 0
POINTS_PER_BRICK = 10
