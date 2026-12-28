# tests/ui/test_inputs_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.inputs_page import InputsPageElms, InputsPage

@allure.feature("Inputs")
@allure.story("Базовая проверка страницы Inputs и работа с полем type='number'")
@allure.title("Тест: Открытие страницы Inputs и валидация контента")
@allure.description(
    "Проверяет переход на страницу Inputs через меню, корректность URL, "
    "видимость элементов и базовое поведение поля ввода типа number."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_inputs_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Inputs через меню ---
    with allure.step("2. Переход на страницу Inputs через меню"):
        user.click_element(MainPageElms.LINK_INPUTS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = InputsPageElms()

        header_locator = page.locator(elms.HEADER)
        label_number_locator = page.locator(elms.LABEL_NUMBER)
        field_number_locator = page.locator(elms.FIELD_NUMBER)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/inputs" in page.url, f"Ожидался URL с '/inputs', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка страницы"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Inputs' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка подписи над полем ввода ---
    with allure.step("6. Проверка видимости подписи 'Number'"):
        label_number_locator.wait_for(state="visible", timeout=3000)
        assert label_number_locator.is_visible(), "Подпись 'Number' не видна"

    # --- Шаг 7: Проверка поля ввода ---
    with allure.step("7. Проверка видимости и состояния поля ввода"):
        field_number_locator.wait_for(state="visible", timeout=3000)
        assert field_number_locator.is_visible(), "Поле ввода не видно"
        assert field_number_locator.is_enabled(), "Поле ввода должно быть активным"
        field_type = field_number_locator.get_attribute("type")
        assert field_type == "number", f"Ожидаемый тип поля: 'number', но получен: '{field_type}'"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 9: Сценарий — работа с полем ввода ---
    with allure.step("9. Сценарий 1: Ввод корректного числового значения"):
        test_value = "42"
        field_number_locator.fill(test_value)
        current_value = field_number_locator.input_value()
        assert current_value == test_value, \
            f"Ожидалось значение '{test_value}', но получено: '{current_value}'"

    # --- Шаг 10: Сценарий — очистка поля ---
    with allure.step("10. Сценарий 2: Очистка поля ввода"):
        field_number_locator.clear()
        assert field_number_locator.input_value() == "", "Поле не очистилось после clear()"

    # --- Шаг 11: Фиксация визуального состояния (Скриншот) ---
    with allure.step("11. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"inputs_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Inputs",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 12: Финальный отчёт в Allure ---
    with allure.step("12. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Тип поля ввода: {field_type}\n"
            f"Введённое значение: {test_value}\n"
            f"Очистка поля: ✅\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Inputs",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Inputs успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"👀 Поле ввода: видно, активно, тип='number'")
    debug_print(f"🚀 Ввод значения: {test_value} — успешно")
    debug_print(f"✅ Очистка поля: выполнена")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")