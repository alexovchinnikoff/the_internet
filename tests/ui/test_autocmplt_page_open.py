# tests/ui/test_autocmplt_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.autocmplt_page import AutocmpltPage, AutocmpltPageElms

@allure.feature("Autocomplete Page")
@allure.story("Проверка открытия страницы Autocomplete")
@allure.title("Тест: Базовая валидация страницы Autocomplete")
@allure.severity(allure.severity_level.CRITICAL)
def test_autocmplt_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # Шаг 1: Переход на главную страницу
    with allure.step("Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # Шаг 2: Переход на страницу Autocomplete
    with allure.step("Клик по ссылке для перехода на страницу Autocomplete"):
        user.click_element(MainPageElms.LINK_AUTOCMPLT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # Шаг 3: Инициализация локаторов
    elms = AutocmpltPageElms()
    header_locator = page.locator(elms.HEADER)
    field_locator = page.locator(elms.FIELD)

    # Шаг 4: Базовая проверка URL и элементов
    with allure.step("Проверка URL и видимости заголовка"):
        assert "/autocomplete" in page.url, f"Ожидался URL с '/autocomplete', но получен: {page.url}"
        assert header_locator.count() > 0, "Заголовок отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок не виден"

        # Проверка поля ввода — ключевой момент
        assert field_locator.count() > 0, "Поле ввода (autocomplete) отсутствует в DOM"
        assert field_locator.is_visible(), "Поле ввода не видно"

    # Шаг 5: Фиксация результатов
    with allure.step("Фиксация результатов"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Поле ввода: {'НАЙДЕНО И ВИДИМО' if field_locator.is_visible() else 'НЕ НАЙДЕНО ИЛИ НЕ ВИДИМО'}\n"
            f"Статус: Базовые элементы присутствуют",
            name="Детали проверки Autocomplete",
            attachment_type=allure.attachment_type.TEXT
        )

    # Шаг 6: Скриншот
    with allure.step("Создание скриншота"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "autocmplt_page_open.png")
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="Autocomplete Screenshot", attachment_type=allure.attachment_type.PNG)

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Autocomplete загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"🖥️ Поле ввода: {'ВИДИМО' if field_locator.is_visible() else 'НЕ ВИДИМО'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")