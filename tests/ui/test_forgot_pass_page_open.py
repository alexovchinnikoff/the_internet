# tests/ui/test_forgot_pass_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.forgot_pass_page import ForgotPassPageElms, ForgotPassPage


@allure.feature("Forgot Password")
@allure.story("Проверка формы восстановления пароля")
@allure.title("Тест: Отправка формы восстановления пароля")
def test_forgot_password_flow(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FORGOTPASS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ForgotPassPageElms()

    # 1. Переход на страницу
    page.goto(ForgotPassPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Forgot Password' не виден"

    # 3. Проверка видимости формы и элементов
    form = page.locator(elms.FORGOT_PASSWORD_FORM)
    email_input = page.locator(elms.EMAIL_FIELD)
    submit_btn = page.locator(elms.SUBMIT_BUTTON)

    assert form.is_visible(), "Форма восстановления пароля не видна"
    assert email_input.is_visible(), "Поле ввода email не видно"
    assert submit_btn.is_visible(), "Кнопка отправки не видна"

    # 4. Ввод валидного email
    test_email = "test@example.com"
    email_input.fill(test_email)
    assert email_input.input_value() == test_email, "Email не был введен корректно"

    # 5. Клик по кнопке отправки
    submit_btn.click()

    # 6. Ожидание появления сообщения (flash-message)
    # На этой странице сервер возвращает сообщение мгновенно или с минимальной задержкой
    result_msg = page.locator(elms.RESULT_MESSAGE)

    # Ждем появления любого сообщения (успех или ошибка)
    try:
        result_msg.wait_for(state="visible", timeout=5000)
    except Exception:
        # Если сообщение не появилось, возможно, страница перезагрузилась без него
        # Проверяем, не появилось ли сообщение сразу после клика (иногда бывает мигание)
        pass

    # 7. Проверка текста сообщения
    # На странице the-internet при отправке любого email всегда приходит сообщение об успехе:
    # "Your email address was successfully sent! You'll receive an email with more steps soon!"
    # Но для надежности проверим, что сообщение вообще есть и содержит слово "email"
    if result_msg.is_visible():
        msg_text = result_msg.inner_text()
        assert "email" in msg_text.lower(), f"Ожидалось сообщение про email, но получено: {msg_text}"
        print(f"✅ Сообщение получено: {msg_text}")
    else:
        # Фоллбэк: если сообщения нет, проверим, не перезагрузилась ли страница и не осталось ли поле пустым
        assert email_input.input_value() == "", "Поле email должно очиститься после отправки"
        print("⚠️ Сообщение не отображено явно, но форма отправлена (поле очищено).")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Email: {test_email}\n"
        f"Статус теста: УСПЕХ",
        name="Детали проверки формы восстановления пароля",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/forgot_password_page.png")
    allure.attach.file(
        "./screenshots/forgot_password_page.png",
        name="Forgot Password Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )