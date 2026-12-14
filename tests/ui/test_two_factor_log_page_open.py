# tests/ui/test_two_factor_log_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.two_factor_log_page import TwoFactorLogPage, TwoFactorLogPageElms


@allure.feature("Two-Factor Login Page")
@allure.story("Проверка навигации и отображения элементов страницы двухфакторной аутентификации")
@allure.title("Тест: Открытие страницы Two-Factor Login и валидация базовых элементов")
@allure.description(
    "Проверяет базовый сценарий открытия страницы двухфакторной аутентификации:\n"
    "1. Переход на страницу Two-Factor Login с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и подзаголовка страницы.\n"
    "4. Наличие формы логина и её элементов (поля ввода, метки, кнопка).\n"
    "5. Наличие вспомогательных элементов (skip-link, home-link, footer).\n"
    "6. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка потока аутентификации (заполнение формы и переход) вынесена в отдельный тест."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_two_factor_log_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Two-Factor Login:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL.

    Проверка потока аутентификации (заполнение формы, отправка, переход) вынесена в отдельный тест.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Two-Factor Login ---
    with allure.step("Клик по ссылке для перехода на страницу Two-Factor Login"):
        user.click_element(MainPageElms.LINK_TWOFACTORLOG)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Two-Factor Login"):
        elms = TwoFactorLogPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        login_form_locator = page.locator(elms.LOGIN_FORM)
        username_input_locator = page.locator(elms.USERNAME_INPUT)
        password_input_locator = page.locator(elms.PASSWORD_INPUT)
        username_label_locator = page.locator(elms.USERNAME_LABEL)
        password_label_locator = page.locator(elms.PASSWORD_LABEL)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/two_factor" in page.url, f"Ожидался URL с '/two-factor', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Подзаголовок страницы не виден"
        assert login_form_locator.is_visible(), "Форма логина не найдена"
        assert username_input_locator.is_visible(), "Поле username не видно"
        assert password_input_locator.is_visible(), "Поле password не видно"
        assert username_label_locator.is_visible(), "Метка username не видна"
        assert password_label_locator.is_visible(), "Метка password не видна"
        assert submit_button_locator.is_visible(), "Кнопка отправки формы не видна"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Подзаголовок: {description_locator.inner_text()}\n"
            f"Статус формы логина: {'найдена' if login_form_locator.is_visible() else 'не найдена'}\n"
            f"Поле username: {'видно' if username_input_locator.is_visible() else 'не видно'}\n"
            f"Поле password: {'видно' if password_input_locator.is_visible() else 'не видно'}\n"
            f"Метка username: {'видна' if username_label_locator.is_visible() else 'не видна'}\n"
            f"Метка password: {'видна' if password_label_locator.is_visible() else 'не видна'}\n"
            f"Кнопка отправки: {'видна' if submit_button_locator.is_visible() else 'не видна'}\n"
            f"Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки базовых элементов Two-Factor Login",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        screenshot_path = "./screenshots/two_factor_log_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Two-Factor Login Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Two-Factor Login загружена корректно\n"
            "✓ URL соответствует ожидаемому (/two-factor-login)\n"
            "✓ Заголовок и подзаголовок страницы видны\n"
            "✓ Форма логина и все её элементы присутствуют\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) найдены",
            name="Итог проверки открытия страницы Two-Factor Login",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Two-Factor Login успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Подзаголовок: {description_locator.inner_text()}")
    debug_print(f"🔗 Форма логина: {'найдена' if login_form_locator.is_visible() else 'не найдена'}")
    debug_print(f"👤 Поле username: {'видно' if username_input_locator.is_visible() else 'не видно'}")
    debug_print(f"🔑 Поле password: {'видно' if password_input_locator.is_visible() else 'не видно'}")
    debug_print(f"🔍 Метка username: {'видна' if username_label_locator.is_visible() else 'не видна'}")
    debug_print(f"🔍 Метка password: {'видна' if password_label_locator.is_visible() else 'не видна'}")
    debug_print(f"➡️ Кнопка отправки: {'видна' if submit_button_locator.is_visible() else 'не видна'}")
    debug_print(f"🔗 Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}")
    debug_print(f"🏠 Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}")
    debug_print(f"⛶ Футер: {'найден' if footer_locator.is_visible() else 'не найден'}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")