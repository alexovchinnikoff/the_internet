# tests/ui/test_key_press_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.key_press_page import KeyPressPageElms, KeyPressPage

@allure.feature("Key Presses")
@allure.story("Базовая проверка страницы Key Presses")
@allure.title("Тест: Открытие страницы Key Presses и проверка базовой структуры")
@allure.description(
    "Проверяет переход на страницу Key Presses через меню, корректность URL, "
    "наличие ключевых элементов в DOM и их базовое состояние (включая скрытый лог результатов)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_key_press_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Key Presses через меню ---
    with allure.step("2. Переход на страницу Key Presses через меню"):
        user.click_element(MainPageElms.LINK_KEYPRESS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = KeyPressPageElms()

        header_locator = page.locator(elms.HEADER)
        input_field_locator = page.locator(elms.INPUT_FIELD)
        result_log_locator = page.locator(elms.RESULT_LOG)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/key_presses" in page.url, f"Ожидался URL с '/key_presses', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка страницы"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Key Presses' не виден"

    # --- Шаг 6: Проверка основных элементов формы ---
    with allure.step("6. Проверка наличия и базового состояния элементов формы"):
        # Поле ввода должно быть видимым сразу
        input_field_locator.wait_for(state="visible", timeout=3000)
        assert input_field_locator.is_visible(), "Поле ввода не видно"

        # Лог должен существовать в DOM, даже если скрыт до взаимодействия
        assert result_log_locator.count() > 0, "Элемент лога результатов не найден в DOM"

        # Проверяем, что лог пуст в начале (даже если скрыт)
        log_text = result_log_locator.inner_text()
        assert log_text == "", f"Поле результата не должно содержать текста до нажатия: '{log_text}'"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/key_press_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Key Presses",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Финальный отчёт в Allure ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Элемент лога найден в DOM: ✅\n"
            f"Лог пуст до взаимодействия: ✅\n"
            f"Поле ввода видно: ✅\n"
            f"Вспомогательные элементы: все найдены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Key Presses Page",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Key Presses успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Лог пуст до взаимодействия: '{log_text}'")
    debug_print(f"👀 Элемент лога найден в DOM: {result_log_locator.count() > 0}")
    debug_print(f"⌨️ Поле ввода видно: {input_field_locator.is_visible()}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")