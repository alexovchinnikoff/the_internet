# tests/ui/test_canvas_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.canvas_page import CanvasPage, CanvasPageElms

@allure.feature("Canvas Page")
@allure.story("Проверка навигации и базовых элементов страницы Canvas")
@allure.title("Тест: Открытие страницы Canvas и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Canvas:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (рисование в канвасе) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_canvas_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Canvas:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие описательного текста.

    Проверка интерактивного поведения (работа с канвасом) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Canvas ---
    with allure.step("Клик по ссылке для перехода на страницу Canvas"):
        user.click_element(MainPageElms.LINK_CANVAS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = CanvasPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/canvas" in page.url, f"Ожидался URL с '/canvas', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем описание
        assert description_locator.count() > 0, "Описание страницы отсутствует в DOM"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {'ВИДНО' if description_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Canvas",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "canvas_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Canvas Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Canvas загружена корректно\n"
            "✓ URL соответствует ожидаемому (/canvas)\n"
            "✓ Заголовок и описание видны\n"
            "⚠️ Проверка интерактивного поведения (работа с канвасом) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Canvas",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Canvas успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")