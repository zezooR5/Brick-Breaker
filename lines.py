"""
lines.py - مسؤولية العضو رقم 2 (Drawing Primitives - Lines & Rectangles)
يحتوي على دوال رسم البكسل، الخطوط المستقيمة، والمستطيلات.
"""

def set_pixel(surface, x, y, color):
    """
    تلوين بكسل محدد على السطح.
    
    المدخلات:
        surface: نافذة اللعبة أو السطح الذي سيتم الرسم عليه (pygame.Surface)
        x: الإحداثي الأفقي للبكسل (int)
        y: الإحداثي الرأسي للبكسل (int)
        color: لون البكسل بنظام RGB مثل (255, 255, 255)
    
    المخرجات:
        None
    """
    # TODO (Role 2): كتابة منطق رسم بكسل واحد (مثلاً باستخدام surface.set_at)
    if 0 <= int(x) < surface.get_width() and 0 <= int(y) < surface.get_height():
        surface.set_at((int(x), int(y)), color)


def draw_line(surface, x0, y0, x1, y1, color):
    """
    رسم خط مستقيم بين نقطتين (x0, y0) و (x1, y1).
    
    المدخلات:
        surface: السطح المطلوب الرسم عليه
        x0, y0: إحداثيات نقطة البداية (int)
        x1, y1: إحداثيات نقطة النهاية (int)
        color: لون الخط بنظام RGB
        
    المخرجات:
        None
    """
    # TODO (Role 2): تطبيق خوارزمية رسم الخط المستقيم (مثل خوارزمية Bresenham أو DDA)
    pass


def draw_rect(surface, x, y, w, h, color):
    """
    رسم مستطيل (إطار أو معبأ) بإحداثيات وأبعاد محددة.
    
    المدخلات:
        surface: السطح المطلوب الرسم عليه
        x, y: إحداثيات الزاوية العلوية اليسرى للمستطيل (int)
        w: عرض المستطيل (int)
        h: ارتفاع المستطيل (int)
        color: لون المستطيل بنظام RGB
        
    المخرجات:
        None
    """
    # TODO (Role 2): تطبيق رسم المستطيل بالاعتماد على دوال الخطوط أو الأضلاع الأربعة
    pass
