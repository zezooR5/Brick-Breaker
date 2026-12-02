"""
main.py - نقطة انطلاق وتشغيل اللعبة (Role 1 - Integration)
يقوم بتهيئة Pygame، إنشاء النافذة، ضبط حلقة اللعبة (Game Loop)،
قراءة مدخلات المستخدم واستدعاء التحديث والرسم.
"""

import sys
import pygame
import settings
from game_state import new_game, update
from display import draw_scene

def main():
    # 1. تهيئة مكتبة pygame
    pygame.init()
    pygame.font.init()

    # 2. إنشاء نافذة اللعبة وضبط أبعادها وعنوانها
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption("Brick Breaker - Team Project")

    # 3. إنشاء كائن الساعة للتحكم في عدد الإطارات في الثانية (FPS)
    clock = pygame.time.Clock()

    # 4. تهيئة حالة اللعبة الابتدائية
    state = new_game()

    # 5. متغير التحكم في استمرار اللعبة
    running = True

    # ==========================================
    # حلقة اللعبة الرئيسية (Main Game Loop)
    # ==========================================
    while running:
        # حساب فرق الوقت (Delta Time) بالثواني
        # clock.tick(settings.FPS) تعيد الوقت بالمللي ثانية، نقسم على 1000 للحصول على الثواني
        dt = clock.tick(settings.FPS) / 1000.0

        # أ) معالجة الأحداث (Event Handling)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    if state.get("game_won"):
                        state = new_game(level=state.get("level", 1) + 1, score=state.get("score", 0))
                    elif state.get("game_over"):
                        state = new_game(level=state.get("level", 1) + 1)

        # ب) قراءة حركة اللاعب من لوحة المفاتيح
        keys = pygame.key.get_pressed()
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1

        # ج) تحديث منطق اللعبة (Update)
        state = update(state, direction, dt)

        # د) رسم المشهد بالكامل (Render)
        draw_scene(screen, state)

        # هـ) تحديث ما يظهر على الشاشة (Flip)
        pygame.display.flip()

    # 6. إغلاق Pygame والخروج بأمان
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
