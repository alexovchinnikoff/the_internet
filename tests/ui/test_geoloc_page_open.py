# tests/ui/test_geoloc_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.geoloc_page import GeolocPageElms, GeolocPage

@allure.feature("Geolocation")
@allure.story("Базовая проверка страницы Geolocation")
@allure.title("Тест: Открытие страницы Geolocation и валидация контента")
@allure.description(
    "Проверяет переход на страницу Geolocation через меню, корректность URL, "
    "видимость заголовка, описания и ключевых элементов страницы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_geoloc_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Geolocation через меню ---
    with allure.step("2. Переход на страницу Geolocation через меню"):
        user.click_element(MainPageElms.LINK_GEOLOC)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("3. Локализация элементов страницы"):
        elms = GeolocPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        get_location_btn_locator = page.locator(elms.GET_LOCATION_BTN)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/geolocation" in page.url, "Неверный URL: страница не перешла на /geolocation"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=5000)
        description_locator.wait_for(state="visible", timeout=5000)

        assert header_locator.is_visible(), "Заголовок 'Geolocation' не виден"
        assert description_locator.is_visible(), "Описание функциональности не видно"

        header_text = header_locator.inner_text()
        description_text = description_locator.inner_text()

    # --- Шаг 6: Проверка кнопки получения локации ---
    with allure.step("6. Проверка видимости и состояния кнопки 'Where am I?'"):
        assert get_location_btn_locator.is_visible(), "Кнопка 'Where am I?' не видна"
        assert get_location_btn_locator.is_enabled(), "Кнопка должна быть активна"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 8: Создание скриншота ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"geoloc_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Geolocation",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Формирование отчёта ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Описание: {description_text}\n"
            f"Кнопка 'Where am I?': видна и активна\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Geolocation",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Geolocation успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📝 Описание: {description_text}")
    debug_print(f"🔧 Кнопка 'Where am I?': видна и активна")
    debug_print(f"📸 Скриншот: {screenshot_path}")