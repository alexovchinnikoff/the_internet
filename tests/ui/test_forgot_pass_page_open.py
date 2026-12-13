# tests/ui/test_forgot_pass_page_open.py
# tests/ui/test_forgot_pass_page_open.py
import allure
import os
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.forgot_pass_page import ForgotPassPageElms, ForgotPassPage

@allure.feature("Forgot Password")
@allure.story("Базовая проверка страницы восстановления пароля")
@allure.title("Тест: Открытие страницы Forgot Password и валидация контента")
@allure.description(
    "Проверяет переход на страницу Forgot Password через меню, корректность URL, "
    "видимость заголовка, формы и её ключевых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_forgot_pass_page_open(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Forgot Password через меню ---
    with allure.step("2. Переход на страницу Forgot Password через меню"):
        user.click_element(MainPageElms.LINK_FORGOTPASS)
        user.wait_sec(2)

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("3. Локализация элементов страницы"):
        elms = ForgotPassPageElms()

        header_locator = page.locator(elms.HEADER)
        form_locator = page.locator(elms.FORGOT_PASSWORD_FORM)
        email_field_locator = page.locator(elms.EMAIL_FIELD)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/forgot_password" in page.url, "Неверный URL: страница не перешла на /forgot_password"

    # --- Шаг 5: Проверка заголовка ---
    with allure.step("5. Проверка видимости заголовка"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Forgot Password' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка видимости формы и её элементов ---
    with allure.step("6. Проверка видимости формы и её полей"):
        form_locator.wait_for(state="visible", timeout=5000)
        assert form_locator.is_visible(), "Форма восстановления пароля не видна"

        assert email_field_locator.is_visible(), "Поле ввода email не видно"
        assert submit_button_locator.is_visible(), "Кнопка отправки не видна"

    # --- Шаг 7: Проверка контейнера сообщений (без взаимодействия) ---
    with allure.step("7. Проверка контейнера для сообщений"):
        flash_container = page.locator(elms.RESULT_MESSAGE)

        print(f"🔍 Ищем контейнер сообщений по локатору: {elms.RESULT_MESSAGE}")
        print(f"📐 Количество найденных элементов: {flash_container.count()}")

        if flash_container.count() == 0:
            print("❌ Контейнер сообщений НЕ найден в DOM")
            # Дополнительно: проверьте базовый контейнер flash-messages
            base_flash = page.locator("//div[@id='flash-messages']")
            print(f"Базовый контейнер #flash-messages найден: {base_flash.count() > 0}")
        else:
            is_visible = flash_container.is_visible()
            print(f"👀 Контейнер сообщений {'виден' if is_visible else 'скрыт'}")

        assert flash_container.count() == 1, "Контейнер сообщений не найден в DOM"


    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 9: Создание скриншота ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = "./screenshots/forgot_password_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Forgot Password",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 10: Формирование отчёта ---
    with allure.step("10. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Форма восстановления пароля: видна\n"
            f"Поле email: видно\n"
            f"Кнопка отправки: видна\n"
            f"Контейнер сообщений: присутствует\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Forgot Password",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print("\n" + "=" * 60)
        print("✅ Страница Forgot Password успешно загружена и проверена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_text}")
        print(f"📁 Форма восстановления пароля: видна")
        print(f"📧 Поле email: видно")
        print(f"🔗 Кнопка отправки: видна")
        print(f"📸 Скриншот: {screenshot_path}")
        print("=" * 60 + "\n")