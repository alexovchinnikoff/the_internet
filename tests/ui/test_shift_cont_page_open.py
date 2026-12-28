# tests/ui/test_shift_cont_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.shift_cont_page import ShiftContPageElms

@allure.feature("Shifting Content")
@allure.story("Базовая проверка страницы Shifting Content")
@allure.title("Тест: Открытие страницы Shifting Content и валидация контента")
@allure.description(
    "Проверяет переход на страницу Shifting Content с главной страницы, "
    "корректность URL, видимость заголовка, описания и ссылок на примеры."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_shift_cont_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Shifting Content через меню ---
    with allure.step("2. Переход на страницу Shifting Content через меню"):
        user.click_element(MainPageElms.LINK_SHIFTCONT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = ShiftContPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        menu_link_locator = page.locator(elms.EXAMPLE_1_MENU)
        image_link_locator = page.locator(elms.EXAMPLE_2_IMAGE)
        list_link_locator = page.locator(elms.EXAMPLE_3_LIST)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/shifting_content" in page.url, f"Ожидался URL с '/shifting_content', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок страницы 'Shifting Content' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка наличия ссылок на примеры ---
    with allure.step("6. Проверка наличия ссылок на примеры"):
        assert menu_link_locator.is_visible(), "Ссылка на Example 1 (Menu) не найдена"
        assert image_link_locator.is_visible(), "Ссылка на Example 2 (Image) не найдена"
        assert list_link_locator.is_visible(), "Ссылка на Example 3 (List) не найдена"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"shift_cont_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Shifting Content",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Ссылки на примеры: все найдены\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Shifting Content",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Shifting Content успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"🔗 Ссылка Menu: видна")
    debug_print(f"🔗 Ссылка Image: видна")
    debug_print(f"🔗 Ссылка List: видна")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")