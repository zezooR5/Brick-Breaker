"""
main.py - Entry Point of the Brick Breaker Game
Role 1: Project Structure & Integration

نقطة تشغيل اللعبة الأساسية:
- تهيئة مكتبة Pygame
- إنشاء وتكوين نافذة اللعبة
- إدارة حلقة اللعبة الأساسية (Game Loop)
- قراءة مدخلات لوحة المفاتيح
- استدعاء التحديث (update) والرسم (draw_scene)
- حساب الزمن المنقضي بين الإطارات (dt)
- الإغلاق النظيف عند الخروج
"""
import sys
import pygame
import settings
import game_state
import display

def main():
    # 1. تهيئة محرك Pygame
    pygame.init()

    # 2. إنشاء نافذة اللعبة وتعيين الأبعاد من settings
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption(settings.WINDOW_TITLE)

    # 3. إنشاء كائن Clock لضبط معدل الإطارات (FPS) وحساب dt
    clock = pygame.time.Clock()

    # 4. إنشاء حالة لعبة جديدة
    state = game_state.new_game()

    # متغير التحكم في استمرار حلقة اللعبة
    running = True

    # ==========================================
    # حلقة اللعبة الأساسية (Main Game Loop)
    # ==========================================
    while running:
        # حساب الفارق الزمني بالثواني (Delta Time)
        # clock.tick تعيد الزمن بالمللي ثانية، نقسم على 1000 للحصول على الثواني
        dt = clock.tick(settings.FPS) / 1000.0

        # أ. معالجة الأحداث (Event Handling)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    # إعادة تشغيل اللعبة بالضغط على زر R
                    state = game_state.new_game()

        # ب. قراءة مدخلات لوحة المفاتيح لحركة المضرب المستمرة
        # اتجاه الحركة: -1 لليسار، 1 لليمين، 0 ثبات
        direction = 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1

        # ج. تحديث منطق اللعبة
        game_state.update(state, direction, dt)

        # د. رسم المشهد بالكامل
        display.draw_scene(screen, state)

        # هـ. تحديث الشاشة لعرض الإطار الجديد
        pygame.display.flip()

    # 5. الإغلاق النظيف عند الخروج من الحلقة
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
