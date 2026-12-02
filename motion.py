"""
motion.py - مسؤولية العضو رقم 5 (Physics & Motion)
يحتوي على حسابات حركة الكرة والمضرب بناءً على فرق الوقت (dt).
"""

import settings


def move_ball(ball, dt):
    """
    تحديث موقع الكرة بالاعتماد على سرعتها وفرق الوقت (dt).
    
    المدخلات:
        ball: قاموس يحتوي على بيانات الكرة (x, y, vx, vy, r)
        dt: فرق الوقت بين الإطار الحالي والسابق بالثواني (float)
        
    المخرجات:
        ball: نفس القاموس بعد تحديث x و y
    """
    ball["x"] += ball["vx"] * dt
    ball["y"] += ball["vy"] * dt
    return ball


def move_paddle(paddle, direction, dt, screen_w):
    """
    تحريك المضرب أفقياً فقط والتأكد من عدم خروجه خارج حدود الشاشة.
    
    المدخلات:
        paddle: قاموس يحتوي على بيانات المضرب (x, y, w, h, speed)
        direction: اتجاه الحركة (-1 لليسار، +1 لليمين، 0 ثبات) (int)
        dt: فرق الوقت بالثواني (float)
        screen_w: عرض الشاشة لمنع المضرب من الخروج عن الحواف (int)
        
    المخرجات:
        paddle: نفس القاموس بعد تحديث إحداثي x
    """
    speed = paddle.get("speed", settings.PADDLE_SPEED)
    paddle["x"] += direction * speed * dt

    if paddle["x"] < 0:
        paddle["x"] = 0

    if paddle["x"] + paddle["w"] > screen_w:
        paddle["x"] = screen_w - paddle["w"]

    return paddle
