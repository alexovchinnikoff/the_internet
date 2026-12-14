# tests/ui/test_local_tz_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.local_tz_page import LocalTZPageElms


@allure.feature("Locale & Time Zone")
@allure.story("Базовая проверка страницы локализации и часовых поясов")
@allure.title("Тест: Открытие страницы Locale & Time Zone и валидация контента")
@allure.description(
    "Проверяет переход на страницу с локализацией, корректность URL, видимость заголовка, "
    "описания и ключевых элементов таблицы с данными браузера."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_local_tz_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Locale & Time Zone через меню ---
    with allure.step("2. Переход на страницу Locale & Time Zone через меню"):
        # Убедитесь, что имя локатора совпадает с тем, что в MainPageElms
        user.click_element(MainPageElms.LINK_LOCALTZ)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = LocalTZPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)

        greeting_locator = page.locator(elms.GREETING_TEXT)
        server_lang_val_locator = page.locator(elms.SERVER_LANGUAGE_VALUE)

        lang_links_locator = page.locator(elms.LANGUAGE_LINKS)
        browser_locale_table_locator = page.locator(elms.BROWSER_LOCALE_TABLE)

        browser_lang_val_locator = page.locator(elms.BROWSER_LANGUAGE_VALUE)
        timezone_val_locator = page.locator(elms.TIMEZONE_VALUE)
        date_val_locator = page.locator(elms.DATE_VALUE)
        number_val_locator = page.locator(elms.NUMBER_VALUE)
        price_val_locator = page.locator(elms.PRICE_VALUE)

        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/locale" in page.url, f"Ожидался URL с '/locale', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Locale & Time Zone' не виден"

        desc_locator.wait_for(state="visible", timeout=5000)
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка приветствия и языка сервера ---
    with allure.step("6. Проверка приветствия и языка сервера"):
        greeting_locator.wait_for(state="visible", timeout=5000)
        greeting_text = greeting_locator.inner_text()
        assert greeting_text.strip() != "", f"Приветствие пустое: '{greeting_text}'"

        server_lang_text = server_lang_val_locator.inner_text()
        assert server_lang_text.strip() != "", f"Язык сервера не определён: '{server_lang_text}'"

    # --- Шаг 7: Проверка ссылок переключения языка ---
    with allure.step("7. Проверка ссылок переключения языка"):
        lang_links_count = lang_links_locator.count()
        assert lang_links_count == 5, f"Ожидается 5 ссылок на языки, найдено: {lang_links_count}"

    # --- Шаг 8: Проверка таблицы данных браузера ---
    with allure.step("8. Проверка таблицы данных браузера"):
        browser_locale_table_locator.wait_for(state="visible", timeout=5000)
        assert browser_locale_table_locator.is_visible(), "Таблица локали браузера не видна"

        browser_lang_text = browser_lang_val_locator.inner_text()
        assert browser_lang_text.strip() != "", f"Язык браузера не определён: '{browser_lang_text}'"

        timezone_text = timezone_val_locator.inner_text()
        assert timezone_text.strip() != "", f"Часовой пояс не определён: '{timezone_text}'"

        date_text = date_val_locator.inner_text()
        assert date_text.strip() != "", f"Дата не отформатирована: '{date_text}'"

        number_text = number_val_locator.inner_text()
        assert number_text.strip() != "", f"Число не отформатировано: '{number_text}'"

        price_text = price_val_locator.inner_text()
        assert price_text.strip() != "", f"Цена не отформатирована: '{price_text}'"

    # --- Шаг 9: Проверка вспомогательных элементов ---
    with allure.step("9. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 10: Фиксация визуального состояния (Скриншот) ---
    with allure.step("10. Создание скриншота страницы"):
        screenshot_path = "./screenshots/locale_tz_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Locale & Time Zone",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("11. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Приветствие: '{greeting_text}'\n"
            f"Язык сервера: '{server_lang_text}'\n"
            f"Язык браузера: '{browser_lang_text}'\n"
            f"Часовой пояс: '{timezone_text}'\n"
            f"Дата: '{date_text}'\n"
            f"Число: '{number_text}'\n"
            f"Цена: '{price_text}'\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Locale & Time Zone",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Locale & Time Zone успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"👋 Приветствие: '{greeting_text}'")
    debug_print(f"🌐 Язык сервера: '{server_lang_text}'")
    debug_print(f"🗺️ Язык браузера: '{browser_lang_text}'")
    debug_print(f"🕒 Часовой пояс: '{timezone_text}'")
    debug_print(f"📅 Дата: '{date_text}'")
    debug_print(f"🔢 Число: '{number_text}'")
    debug_print(f"💰 Цена: '{price_text}'")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")