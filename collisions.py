"""
collisions.py - مسؤولية العضو رقم 6 (Collision Detection)
يحتوي على فحص وتحديد التصادمات (الكرة مع الجدران، المضرب، والطوب).
"""


def _circle_rect_collision(ball, rect):
    """دالة مساعدة لفحص التصادم بين دائرة الكرة ومستطيل (مضرب أو طوبة)."""
    closest_x = max(rect["x"], min(ball["x"], rect["x"] + rect["w"]))
    closest_y = max(rect["y"], min(ball["y"], rect["y"] + rect["h"]))
    dx = ball["x"] - closest_x
    dy = ball["y"] - closest_y
    return (dx * dx + dy * dy) <= (ball["r"] * ball["r"])


def hit_wall(ball, w, h):
    """
    فحص تصادم الكرة مع جدران الشاشة الأربعة (أعلى، يمين، يسار، وقاع).
    
    المدخلات:
        ball: قاموس يحتوي على بيانات الكرة (x, y, vx, vy, r)
        w: عرض الشاشة (int)
        h: ارتفاع الشاشة (int)
        
    المخرجات:
        str أو None: 
            - 'left' أو 'right' في حال اصطدام بالجانبين
            - 'top' في حال اصطدام بالسقف
            - 'bottom' في حال سقوط الكرة من الأسفل
            - None في حال عدم وجود تصادم
    """
    r = ball["r"]
    if ball["x"] - r <= 0:
        ball["x"] = float(r)
        return "left"
    if ball["x"] + r >= w:
        ball["x"] = float(w - r)
        return "right"
    if ball["y"] - r <= 0:
        ball["y"] = float(r)
        return "top"
    if ball["y"] + r >= h:
        return "bottom"
    return None


def hit_paddle(ball, paddle):
    """
    فحص تصادم الكرة مع المضرب.
    
    المدخلات:
        ball: قاموس يحتوي على بيانات الكرة (x, y, vx, vy, r)
        paddle: قاموس يحتوي على بيانات المضرب (x, y, w, h)
        
    المخرجات:
        bool: True إذا حدث تصادم بين الكرة والمضرب، و False إذا لم يحدث
    """
    return _circle_rect_collision(ball, paddle)


def hit_brick(ball, brick):
    """
    فحص تصادم الكرة مع طوبة معينة.
    
    المدخلات:
        ball: قاموس يحتوي على بيانات الكرة (x, y, vx, vy, r)
        brick: قاموس يحتوي على بيانات الطوبة (x, y, w, h, alive)
        
    المخرجات:
        bool: True إذا اصطدمت الكرة بطوبة حية (alive == True)، و False في غير ذلك
    """
    if not brick.get("alive", True):
        return False
    return _circle_rect_collision(ball, brick)
