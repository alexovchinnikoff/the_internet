# tests/ui/test_form_vaid_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.form_val_page import FormValPageElms, FormValPage

@allure.feature("Form Validation")
@allure.story("Базовая проверка страницы Form Validation")
@allure.title("Тест: Открытие страницы Form Validation и валидация контента")
@allure.description(
    "Проверяет переход на страницу Form Validation через меню, корректность URL, "
    "видимость заголовка, описания, формы и её ключевых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_form_val_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Form Validation через меню ---
    with allure.step("2. Переход на страницу Form Validation через меню"):
        user.click_element(MainPageElms.LINK_FORMVALID)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("3. Локализация элементов страницы"):
        elms = FormValPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        form_locator = page.locator(elms.SIGNUP_FORM)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/form_validation" in page.url, "Неверный URL: страница не перешла на /form_validation"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=5000)
        description_locator.wait_for(state="visible", timeout=5000)

        assert header_locator.is_visible(), "Заголовок 'Form Validation' не виден"
        assert description_locator.is_visible(), "Описание функциональности не видно"

        header_text = header_locator.inner_text()
        description_text = description_locator.inner_text()

    # --- Шаг 6: Проверка видимости формы и её элементов ---
    with allure.step("6. Проверка видимости формы регистрации и её полей"):
        form_locator.wait_for(state="visible", timeout=5000)
        assert form_locator.is_visible(), "Форма регистрации не видна"

        # Проверяем видимость всех полей ввода
        assert page.locator(elms.FIELD_USERNAME).is_visible(), "Поле Username не видно"
        assert page.locator(elms.FIELD_EMAIL).is_visible(), "Поле Email не видно"
        assert page.locator(elms.FIELD_AGE).is_visible(), "Поле Age не видно"
        assert page.locator(elms.FIELD_WEBSITE).is_visible(), "Поле Website не видно"
        assert page.locator(elms.FIELD_PASSWORD).is_visible(), "Поле Password не видно"
        assert page.locator(elms.CHECKBOX_TERMS).is_visible(), "Чекбокс 'Принять условия' не виден"
        assert page.locator(elms.SUBMIT_BUTTON).is_visible(), "Кнопка отправки формы не видна"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 8: Создание скриншота ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"form_val_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Form Validation",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Формирование отчёта ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Описание: {description_text}\n"
            f"Форма регистрации: видна\n"
            f"Все поля формы: видны\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Form Validation",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Form Validation успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📝 Описание: {description_text}")
    debug_print(f"📁 Форма регистрации: видна")
    debug_print(f"🔧 Все поля формы: видны")
    debug_print(f"📸 Скриншот: {screenshot_path}")