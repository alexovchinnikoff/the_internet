# tests/ui/test_large_deep_dom_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.large_form_page import LargeFormPageElms

@allure.feature("Large Form")
@allure.story("Базовая проверка страницы большой формы")
@allure.title("Тест: Открытие страницы Large Form и валидация контента")
@allure.description(
    "Проверяет переход на страницу с большой формой, корректность URL, "
    "видимость заголовка, описания и ключевых элементов формы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_large_form_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Large Form через меню ---
    with allure.step("2. Переход на страницу Large Form через меню"):
        user.click_element(MainPageElms.LINK_LARGEFORM)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = LargeFormPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        first_name_locator = page.locator(elms.FIRST_NAME_INPUT)
        submit_btn_locator = page.locator(elms.SUBMIT_BUTTON)
        reset_btn_locator = page.locator(elms.RESET_BUTTON)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/large_form" in page.url, f"Ожидался URL с '/large_form', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Large Form' не виден"

        desc_locator.wait_for(state="visible", timeout=5000)
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка полей секции 'Account' ---
    with allure.step("6. Проверка полей секции 'Account'"):
        first_name_locator.wait_for(state="visible", timeout=3000)
        assert first_name_locator.is_visible(), "Поле 'First Name' не видно"

    # --- Шаг 7: Проверка кнопок формы ---
    with allure.step("7. Проверка кнопок формы"):
        submit_btn_locator.wait_for(state="visible", timeout=3000)
        assert submit_btn_locator.is_visible(), "Кнопка 'Submit' не видна"

        reset_btn_locator.wait_for(state="visible", timeout=3000)
        assert reset_btn_locator.is_visible(), "Кнопка 'Reset' не видна"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = "./screenshots/large_form_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Large Form",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Поле 'First Name': видно\n"
            f"Кнопка 'Submit': видна\n"
            f"Кнопка 'Reset': видна\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Large Form",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Large Form успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"🔤 Поле 'First Name': видно")
    debug_print(f"▶️ Кнопка 'Submit': видна")
    debug_print(f"↺ Кнопка 'Reset': видна")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")