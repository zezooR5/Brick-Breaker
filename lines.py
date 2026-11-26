"""
lines.py - Role 2: Line & Rectangle Drawing
مسؤولية العضو الخاص برسم الخطوط والمستطيلات على مستوى البكسل.
"""

def set_pixel(surface, x, y, color):
    """
    تلوين بكسل محدد على السطح بالإحداثيات (x, y).

    Args:
        surface: سطح الرسم (pygame.Surface).
        x (int): الإحداثي الأفقي للبكسل.
        y (int): الإحداثي الرأسي للبكسل.
        color (tuple): لون البكسل بصيغة RGB (R, G, B).
    """
    # TODO (Role 2): تحقق من الحدود (bounds check) ولون البكسل
    pass


def draw_line(surface, x0, y0, x1, y1, color):
    """
    رسم خط مستقيم بين النقطتين (x0, y0) و (x1, y1) باستخدام خوارزمية الرسم (مثل Bresenham أو DDA).

    Args:
        surface: سطح الرسم (pygame.Surface).
        x0 (int): إحداثي X لنقطة البداية.
        y0 (int): إحداثي Y لنقطة البداية.
        x1 (int): إحداثي X لنقطة النهاية.
        y1 (int): إحداثي Y لنقطة النهاية.
        color (tuple): لون الخط بصيغة RGB.
    """
    # TODO (Role 2): تنفيذ خوارزمية رسم الخط وتلوين البكسلات بواسطة set_pixel
    pass


def draw_rect(surface, x, y, w, h, color):
    """
    رسم حدود مستطيل يبدأ من (x, y) بعرض w وارتفاع h.

    Args:
        surface: سطح الرسم (pygame.Surface).
        x (int): إحداثي X للركن العلوي الأيسر.
        y (int): إحداثي Y للركن العلوي الأيسر.
        w (int): عرض المستطيل.
        h (int): ارتفاع المستطيل.
        color (tuple): لون حدود المستطيل بصيغة RGB.
    """
    # TODO (Role 2): رسم أضلاع المستطيل الأربعة باستخدام draw_line
    pass
