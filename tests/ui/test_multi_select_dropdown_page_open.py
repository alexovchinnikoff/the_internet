# tests/ui/test_multi_window_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.multi_select_dropdown_page import MultiSelectDropdownPageElms

@allure.feature("Multiple Select Dropdown List")
@allure.story("Базовая проверка страницы с множественным выбором")
@allure.title("Тест: Открытие страницы Multiple Select Dropdown и валидация контента")
@allure.description(
    "Проверяет переход на страницу с выпадающим списком, "
    "корректность URL, видимость заголовка, описания и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_multiple_select_dropdown_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Multiple Select через меню ---
    with allure.step("2. Переход на страницу Multiple Select через меню"):
        user.click_element(MainPageElms.LINK_MULTISELDROP)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = MultiSelectDropdownPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        dropdown_locator = page.locator(elms.MULTIPLE_DROPDOWN)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/multiple_dropdown" in page.url, f"Ожидался URL с '/multiple_dropdown', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Multiple Select Dropdown List' не виден"

        desc_locator.wait_for(state="visible", timeout=5000)
        assert desc_locator.is_visible(), "Описание страницы не видно"
        desc_text = desc_locator.inner_text()
        assert "Hold Ctrl (Cmd on a Mac) or Shift to select more than one option." in desc_text, \
            f"В описании отсутствует ключевая фраза. Текст: '{desc_text}'"

    # --- Шаг 6: Проверка наличия выпадающего списка ---
    with allure.step("6. Проверка наличия выпадающего списка с множественным выбором"):
        dropdown_locator.wait_for(state="visible", timeout=5000)
        assert dropdown_locator.is_visible(), "Выпадающий список не виден"

        # Получаем значение атрибута 'multiple'
        multiple_attr = dropdown_locator.get_attribute("multiple")
        assert multiple_attr is not None, "Выпадающий список не имеет атрибута multiple"

    # --- Шаг 7: Проверка наличия опций ---
    with allure.step("7. Проверка наличия всех опций в списке"):
        options = [elms.OPTION_1, elms.OPTION_2, elms.OPTION_3, elms.OPTION_4]
        for option in options:
            option_locator = page.locator(option)
            assert option_locator.is_visible(), f"Опция не видна: {option}"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"multiple_select_dropdown_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Multiple Select Dropdown",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_text}\n"
            f"Выпадающий список: виден, имеет атрибут multiple\n"
            f"Опции: все 4 опции найдены\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Multiple Select Dropdown",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Multiple Select Dropdown успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_text}")
    debug_print(f"🔽 Выпадающий список: найден, атрибут multiple присутствует")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")