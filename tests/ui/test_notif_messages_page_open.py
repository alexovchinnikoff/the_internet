# tests/ui/test_notif_messages_page_open.py
import allure
from playwright.sync_api import Page
from pages.notif_messages_page import NotifMessagesPageElms

@allure.feature("Notification Message")
@allure.story("Проверка уведомлений (flash messages)")
@allure.title("Тест: Работа с уведомлением и его перезагрузка")
def test_notification_message(page: Page):
    elms = NotifMessagesPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/notification_message")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка наличия уведомления
    assert page.locator(elms.NOTIFICATION_MSG).is_visible(), "Уведомление не отображается"
    msg_text = page.text_content(elms.NOTIFICATION_TEXT)
    assert "Action successful" in msg_text, f"Некорректный текст уведомления: {msg_text}"

    # 4. Проверка кнопки закрытия уведомления
    assert page.locator(elms.NOTIFICATION_CLOSE_BTN).is_visible(), "Кнопка закрытия не видна"
    page.click(elms.NOTIFICATION_CLOSE_BTN)
    # Убеждаемся, что уведомление исчезло
    assert not page.locator(elms.NOTIFICATION_MSG).is_visible(), "Уведомление не закрылось"

    # 5. Перезагрузка сообщения через ссылку
    page.click(elms.RELOAD_MSG_LINK)
    page.wait_for_load_state("networkidle")
    # Уведомление должно появиться снова
    page.wait_for_selector(elms.NOTIFICATION_MSG, state="visible")
    assert page.locator(elms.NOTIFICATION_MSG).is_visible(), "Уведомление не появилось после перезагрузки"

    # 6. Фиксация результата
    allure.attach(
        f"Текст уведомления: {msg_text}\n"
        f"Уведомление успешно закрыто и перезагружено",
        name="Детали проверки Notification Message",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/notif_messages_page.png")
    allure.attach.file(
        "./screenshots/notif_messages_page.png",
        name="Notification Message Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )