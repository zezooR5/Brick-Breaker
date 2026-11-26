"""
collisions.py - Role 6: Collision Detection & Response
مسؤولية العضو الخاص باكتشاف التصادمات وردود الفعل (ارتداد الكرة وتدمير الطوب).
"""

def hit_wall(ball, w, h):
    """
    فحص تصادم الكرة مع جدران الشاشة الأربعة وعكس اتجاه سرعتها عند الارتداد.

    Args:
        ball (dict): بيانات الكرة {'x', 'y', 'vx', 'vy', 'r'}.
        w (int): عرض الشاشة.
        h (int): ارتفاع الشاشة.

    Returns:
        str or None: يعيد 'bottom' إذا سقطت الكرة في القاع، أو 'wall' إذا ارتدت من جدار، أو None.
    """
    # TODO (Role 6): فحص التصادم مع الجدار الأيسر والأيمن (عكس vx)
    # فحص التصادم مع السقف (عكس vy)
    # فحص السقوط أسفل الشاشة (bottom)
    return None


def hit_paddle(ball, paddle):
    """
    فحص تصادم الكرة مع المضرب وعكس اتجاهها للأعلى وتعديل زاويتها.

    Args:
        ball (dict): بيانات الكرة.
        paddle (dict): بيانات المضرب {'x', 'y', 'w', 'h'}.

    Returns:
        bool: True إذا حدث تصادم، و False خلاف ذلك.
    """
    # TODO (Role 6): فحص تصادم AABB / Circle-Rect وعكس سرعة الكرة الرأسية
    return False


def hit_brick(ball, brick):
    """
    فحص تصادم الكرة مع طوبة معينة، فإذا حدث تصادم تعكس الكرة ويتم وسم الطوبة بأنها دُمرت.

    Args:
        ball (dict): بيانات الكرة.
        brick (dict): بيانات الطوبة {'x', 'y', 'w', 'h', 'alive', 'color'}.

    Returns:
        bool: True إذا اصطدمت الكرة بالطوبة الحية، و False خلاف ذلك.
    """
    # TODO (Role 6): فحص التصادم إذا كانت brick['alive'] == True
    # ثم عكس سرعة الكرة وجعل brick['alive'] = False
    return False
