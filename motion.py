"""
motion.py - Role 5: Motion & Physics
مسؤولية العضو الخاص بحسابات الحركة وتحديث الإحداثيات بناءً على الزمن (dt).
"""

def move_ball(ball, dt):
    """
    تحديث موقع الكرة بناءً على سرعتها والزمن المنقضي (dt).

    الكرة هي قاموس يحتوي:
    {'x': float, 'y': float, 'vx': float, 'vy': float, 'r': int}

    Args:
        ball (dict): بيانات الكرة.
        dt (float): الفارق الزمني بين الإطارين بالثواني (Delta Time).
    """
    # TODO (Role 5): تحديث x و y بناءً على vx و vy و dt:
    # ball['x'] += ball['vx'] * dt
    # ball['y'] += ball['vy'] * dt
    pass


def move_paddle(paddle, direction, dt, screen_w):
    """
    تحديث موقع المضرب أفقياً مع منعه من الخروج عن حدود الشاشة.

    المضرب هو قاموس يحتوي:
    {'x': float, 'y': float, 'w': int, 'h': int, 'speed': float}

    Args:
        paddle (dict): بيانات المضرب.
        direction (int): اتجاه الحركة (-1 لليسار، 1 لليمين، 0 ثابت).
        dt (float): الفارق الزمني بالثواني.
        screen_w (int): عرض الشاشة بالبكسل لمنع الخروج عن الحواف.
    """
    # TODO (Role 5): تحديث paddle['x'] مع مراعاة الحدود [0, screen_w - paddle['w']]
    pass
