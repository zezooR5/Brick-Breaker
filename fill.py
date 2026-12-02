"""
fill.py - مسؤولية العضو رقم 4 (Flood Fill / Shape Fill Algorithm)
يحتوي على خوارزميات ملء وتعبئة الأشكال المغلقة بالألوان.
"""


def fill_shape(surface, x, y, fill_color, border_color):
    """
    تعبئة شكل مغلق بلون معين بدءاً من نقطة داخلية (x, y) باستخدام Iterative Flood Fill.
    
    المدخلات:
        surface: السطح المطلوب الملء عليه (pygame.Surface)
        x: الإحداثي الأفقي لنقطة البداية (int)
        y: الإحداثي الرأسي لنقطة البداية (int)
        fill_color: اللون المراد التعبئة به بنظام RGB
        border_color: لون الحدود المحيطة بالشكل لمنع تسرب التلوين خارجها
        
    المخرجات:
        None
    """
    w = surface.get_width()
    h = surface.get_height()
    sx, sy = int(x), int(y)

    if not (0 <= sx < w and 0 <= sy < h):
        return

    fill_rgb = tuple(fill_color[:3])
    border_rgb = tuple(border_color[:3])

    start_rgb = tuple(surface.get_at((sx, sy))[:3])
    if start_rgb == border_rgb or start_rgb == fill_rgb:
        return

    stack = [(sx, sy)]
    while stack:
        px, py = stack.pop()
        if not (0 <= px < w and 0 <= py < h):
            continue

        current_rgb = tuple(surface.get_at((px, py))[:3])
        if current_rgb == border_rgb or current_rgb == fill_rgb:
            continue

        surface.set_at((px, py), fill_rgb)
        stack.append((px + 1, py))
        stack.append((px - 1, py))
        stack.append((px, py + 1))
        stack.append((px, py - 1))
