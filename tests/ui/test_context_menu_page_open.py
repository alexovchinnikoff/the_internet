# tests/ui/test_checkboxes_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.context_menu_page import ContextMenuPage, ContextMenuPageElms

@allure.feature("Context Menu Page")
@allure.story("Проверка навигации и базовых элементов страницы Context Menu")
@allure.title("Тест: Открытие страницы Context Menu и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Context Menu:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательных текстов.\n"
    "4. Наличие и видимость интерактивного элемента (бокса для контекстного меню).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (правый клик, вызов меню) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_context_menu_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Context Menu:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие интерактивного элемента для контекстного меню.

    Проверка интерактивного поведения (правый клик, работа меню) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Context Menu ---
    with allure.step("Клик по ссылке для перехода на страницу Context Menu"):
        user.click_element(MainPageElms.LINK_CONTEXTMENU)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = ContextMenuPageElms()

        header_locator = page.locator(elms.HEADER)
        description_upper_locator = page.locator(elms.DESCRIPTION_UPPER)
        description_lower_locator = page.locator(elms.DESCRIPTION_LOWER)
        box_locator = page.locator(elms.BOX)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/context_menu" in page.url, f"Ожидался URL с '/context_menu', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем верхний описательный текст
        assert description_upper_locator.count() > 0, "Верхний описательный текст отсутствует в DOM"
        assert description_upper_locator.is_visible(), "Верхний описательный текст не виден"

        # Проверяем нижний описательный текст
        assert description_lower_locator.count() > 0, "Нижний описательный текст отсутствует в DOM"
        assert description_lower_locator.is_visible(), "Нижний описательный текст не виден"

        # Проверяем наличие и видимость бокса для контекстного меню
        assert box_locator.count() > 0, "Бокс для контекстного меню отсутствует в DOM"
        assert box_locator.is_visible(), "Бокс для контекстного меню не виден"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Верхний текст: {'ВИДЕН' if description_upper_locator.is_visible() else 'НЕ ВИДЕН'}\n"
            f"Нижний текст: {'ВИДЕН' if description_lower_locator.is_visible() else 'НЕ ВИДЕН'}\n"
            f"Бокс для меню: {'НАЙДЕН И ВИДЕН' if box_locator.is_visible() else 'НЕ НАЙДЕН ИЛИ НЕ ВИДЕН'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Context Menu",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "context_menu_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Context Menu Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Context Menu загружена корректно\n"
            "✓ URL соответствует ожидаемому (/context_menu)\n"
            "✓ Заголовок и описательные тексты видны\n"
            "✓ Бокс для контекстного меню присутствует и виден\n"
            "⚠️ Проверка интерактивного поведения (правый клик, вызов меню) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Context Menu",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Context Menu успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Верхний текст: {description_upper_locator.inner_text()[:100]}...")
    debug_print(f"📝 Нижний текст: {description_lower_locator.inner_text()[:100]}...")
    debug_print(f"🖥️ Бокс для меню: {'ВИДЕН' if box_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")