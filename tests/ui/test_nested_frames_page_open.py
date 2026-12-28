# tests/ui/test_nested_frames_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.nested_frames_page import NestedFramesPageElms

@allure.feature("Nested Frames")
@allure.story("Базовая проверка страницы с фреймами")
@allure.title("Тест: Открытие страницы Nested Frames и валидация контента")
@allure.description(
    "Проверяет переход на страницу с фреймами, корректность URL и наличие контента внутри фреймов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_nested_frames_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Nested Frames через меню ---
    with allure.step("2. Переход на страницу Nested Frames через меню"):
        user.click_element(MainPageElms.LINK_NESTEDFRAMES)
        # Даём время на инициализацию frameset и начало загрузки фреймов
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = NestedFramesPageElms()

        # Локаторы для контейнера frameset
        frameset_locator = page.locator(elms.FRAMESET)
        noframes_locator = page.locator(elms.NOFRAMES_CONTENT)

        # Получаем объекты фреймов по имени
        frame_left = page.frame(name="frame-left")
        frame_middle = page.frame(name="frame-middle")
        frame_right = page.frame(name="frame-right")

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/nested_frames" in page.url, f"Ожидался URL с '/nested_frames', но получен: {page.url}"

    # --- Шаг 5: Проверка наличия frameset и noframes ---
    with allure.step("5. Проверка наличия контейнера frameset и noframes"):
        assert frameset_locator.is_visible(), "Frameset не отображается"
        assert noframes_locator.count() > 0, "Элемент <noframes> отсутствует в DOM"

    # --- Шаг 6: Проверка содержимого левого фрейма ---
    with allure.step("6. Проверка содержимого левого фрейма (frame-left)"):
        # Ждём загрузки с увеличенным таймаутом
        frame_left.wait_for_load_state(state="networkidle", timeout=20000)

        # Используем JS для надёжного получения текста
        left_content = frame_left.evaluate("() => document.body?.innerText || document.documentElement.innerText")

        assert "LEFT" in left_content, f"Не найден ожидаемый текст в левом фрейме. Контент: '{left_content}'"

    # --- Шаг 7: Проверка содержимого среднего фрейма ---
    with allure.step("7. Проверка содержимого среднего фрейма (frame-middle)"):
        frame_middle.wait_for_load_state(state="networkidle", timeout=20000)

        middle_content = frame_middle.evaluate("() => document.body?.innerText || document.documentElement.innerText")

        assert "MIDDLE" in middle_content, f"Не найден ожидаемый текст в среднем фрейме. Контент: '{middle_content}'"

    # --- Шаг 8: Проверка содержимого правого фрейма ---
    with allure.step("8. Проверка содержимого правого фрейма (frame-right)"):
        frame_right.wait_for_load_state(state="networkidle", timeout=20000)

        right_content = frame_right.evaluate("() => document.body?.innerText || document.documentElement.innerText")

        assert "RIGHT" in right_content, f"Не найден ожидаемый текст в правом фрейме. Контент: '{right_content}'"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"nested_frames_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Nested Frames",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Frameset: найден и виден\n"
            f"Левый фрейм: текст найден ('LEFT')\n"
            f"Средний фрейм: текст найден ('MIDDLE')\n"
            f"Правый фрейм: текст найден ('RIGHT')\n"
            f"noframes: присутствует в DOM\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Nested Frames",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Nested Frames успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"🖼️ Frameset: найден")
    debug_print(f"📄 Левый фрейм: текст подтверждён")
    debug_print(f"📄 Средний фрейм: текст подтверждён")
    debug_print(f"📄 Правый фрейм: текст подтверждён")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")