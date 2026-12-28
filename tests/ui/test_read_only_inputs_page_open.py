# tests/ui/test_redirect_link_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.read_only_inputs_page import ReadOnlyInputsPageElms


@allure.feature("Read-only Inputs")
@allure.story("Базовая проверка страницы с полями ввода")
@allure.title("Тест: Открытие страницы Read-only Inputs и валидация контента")
@allure.description(
    "Проверяет переход на страницу Read-only Inputs с главной страницы, "
    "корректность URL, видимость заголовка, описания и ключевых элементов формы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_read_only_inputs_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Read-only Inputs через меню ---
    with allure.step("2. Переход на страницу Read-only Inputs через меню"):
        # ИСПРАВЛЕНО: Используем корректный локатор ссылки
        user.click_element(MainPageElms.LINK_READONIN)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = ReadOnlyInputsPageElms()

        header_locator = page.locator(elms.HEADER)
        form_locator = page.locator(elms.READONLY_FORM)
        checkbox_locator = page.locator(elms.CHECKBOX)
        textfield_locator = page.locator(elms.TEXTFIELD)
        always_readonly_locator = page.locator(elms.ALWAYS_READONLY)
        disabled_input_locator = page.locator(elms.DISABLED_INPUT)

        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/readonly" in page.url, f"Ожидался URL с '/readonly', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и формы ---
    with allure.step("5. Проверка видимости заголовка и формы"):
        assert header_locator.is_visible(), "Заголовок 'Read-only Inputs' не виден"
        assert form_locator.is_visible(), "Форма ввода не видна"

        # --- Шаг 6: Проверка начального состояния полей ---
    with allure.step("6. Проверка начального состояния полей ввода"):
        # 1. Проверка обычного текстового поля (textfield)
        initial_textfield_value = textfield_locator.get_attribute("value")
        assert initial_textfield_value == "I am editable", f"Начальное значение textfield некорректно: {initial_textfield_value}"

        # ИСПРАВЛЕНИЕ: Проверяем атрибут readonly через get_attribute
        textfield_readonly_attr = textfield_locator.get_attribute("readonly")
        assert textfield_readonly_attr is None, "Textfield изначально имеет атрибут readonly"

        # 2. Проверка поля always-readonly
        # Оно должно иметь атрибут readonly
        always_readonly_attr = always_readonly_locator.get_attribute("readonly")
        assert always_readonly_attr == "", f"Поле always-readonly не имеет атрибута readonly (получено: {always_readonly_attr})"

        always_readonly_value = always_readonly_locator.get_attribute("value")
        assert always_readonly_value == "You cannot change me", f"Значение always-readonly некорректно: {always_readonly_value}"

        # 3. Проверка отключённого поля (disabled)
        # В Playwright для проверки disabled лучше использовать is_disabled()
        assert disabled_input_locator.is_disabled(), "Поле disabled не отключено"

        disabled_value = disabled_input_locator.get_attribute("value")
        assert disabled_value == "I am disabled", f"Значение disabled поля некорректно: {disabled_value}"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"read_only_inputs_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Read-only Inputs",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Состояние textfield: '{initial_textfield_value}' (не readonly)\n"
            f"Состояние always-readonly: '{always_readonly_value}' (readonly)\n"
            f"Состояние disabled: '{disabled_value}' (disabled)\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Read-only Inputs",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Read-only Inputs успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Textfield: '{initial_textfield_value}' (редактируемый)")
    debug_print(f"🔒 Always Readonly: '{always_readonly_value}' (только чтение)")
    debug_print(f"🚫 Disabled: '{disabled_value}' (отключено)")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")