"""
display.py - مسؤولية العضو رقم 8 (Rendering & Scene Presentation)
مسؤول عن رسم المشهد كاملاً (الخلفية، الطوب، المضرب، الكرة، والنصوص).
"""

import pygame
import settings

def draw_scene(screen, state):
    """
    رسم جميع عناصر اللعبة على الشاشة بحسب حالتها الحالية.
    
    المدخلات:
        screen: نافذة العرض الرئيسية (pygame.Surface)
        state: قاموس حالة اللعبة الحالي (المضرب، الكرة، الطوب، النقاط، المحاولات...)
        
    المخرجات:
        None
    """
    # 1. مسح الشاشة بلون الخلفية
    screen.fill(settings.BACKGROUND_COLOR)

    # TODO (Role 8): استدعاء دوال الرسم (من lines.py, circle.py, fill.py) لرسم:
    # - المضرب (state['paddle'])
    # - الكرة (state['ball'])
    # - الطوب النشط (state['bricks'])
    # - شريط النقاط والفرص (state['score'], state['lives'])
    # - رسائل الفوز أو الخسارة عند تحقق state['game_over'] أو state['game_won']

    # رسم مؤقت وبسيط جداً باستخدام دوال pygame المباشرة للتأكد من أن الشاشة تعمل
    # (سيتم استبدال هذا الجزء من قبل صاحب الدور رقم 8 بالدوال الرياضية للفريق)
    paddle = state['paddle']
    pygame.draw.rect(screen, settings.PADDLE_COLOR, 
                     (int(paddle['x']), int(paddle['y']), int(paddle['w']), int(paddle['h'])))

    ball = state['ball']
    pygame.draw.circle(screen, settings.BALL_COLOR, 
                       (int(ball['x']), int(ball['y'])), int(ball['r']))

    for brick in state['bricks']:
        if brick.get('alive', True):
            pygame.draw.rect(screen, brick.get('color', settings.COLOR_RED),
                             (int(brick['x']), int(brick['y']), int(brick['w']), int(brick['h'])))
