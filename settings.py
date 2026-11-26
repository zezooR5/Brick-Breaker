"""
settings.py - Shared Configuration & Constants
Brick Breaker Project (Role 1: Project Structure & Integration)

هذا الملف يحتوي على جميع الثوابت المشتركة في اللعبة.
لا نكرر أي قيمة في ملفات أخرى، ويتم استيراد القيم من هنا لضمان سهولة التعديل.
"""

# ==========================================
# 1. إعدادات الشاشة ومعدل الإطارات (Display & FPS)
# ==========================================
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60
WINDOW_TITLE = "Brick Breaker - Computer Graphics & Game Project"

# ==========================================
# 2. لوحة الألوان الأساسية (Colors - RGB)
# قيم الألوان تتراوح من 0 إلى 255
# ==========================================
BLACK   = (0, 0, 0)
WHITE   = (255, 255, 255)
GRAY    = (128, 128, 128)
RED     = (255, 75, 75)
ORANGE  = (255, 165, 0)
YELLOW  = (255, 215, 0)
GREEN   = (50, 205, 50)
BLUE    = (65, 105, 225)
CYAN    = (0, 255, 255)
MAGENTA = (255, 0, 255)

# ألوان عناصر اللعبة الافتراضية
BACKGROUND_COLOR = (20, 20, 30)
PADDLE_COLOR     = CYAN
BALL_COLOR       = WHITE
TEXT_COLOR       = WHITE

# ==========================================
# 3. إعدادات المضرب (Paddle Settings)
# ==========================================
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 15
PADDLE_SPEED = 350.0  # سرعة حركة المضرب بالبكسل في الثانية
PADDLE_START_Y = SCREEN_HEIGHT - 40  # المسافة من أعلى الشاشة

# ==========================================
# 4. إعدادات الكرة (Ball Settings)
# ==========================================
BALL_RADIUS = 8
BALL_SPEED_X = 200.0  # السرعة الأفقية الابتدائية (pixels / sec)
BALL_SPEED_Y = -250.0 # السرعة الرأسية الابتدائية (للأعلى سالب)

# ==========================================
# 5. إعدادات الطوب (Bricks Settings)
# ==========================================
BRICK_ROWS = 5
BRICK_COLS = 8
BRICK_GAP = 6          # المسافة الفاصلة بين الطوب
BRICK_OFFSET_TOP = 60  # المسافة بين أول صف وأعلى الشاشة
BRICK_OFFSET_LEFT = 35 # المسافة بين أول عمود ويسار الشاشة

# حساب عرض وارتفاع الطوبة ديناميكياً لتناسب الشاشة
BRICK_WIDTH = (SCREEN_WIDTH - (2 * BRICK_OFFSET_LEFT) - ((BRICK_COLS - 1) * BRICK_GAP)) // BRICK_COLS
BRICK_HEIGHT = 18

# ألوان صفوف الطوب (من الأعلى للأسفل)
BRICK_ROW_COLORS = [
    RED,
    ORANGE,
    YELLOW,
    GREEN,
    BLUE
]
