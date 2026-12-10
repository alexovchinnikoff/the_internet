# tests/ui/test_toasts_page_open.py
import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.toasts_page import ToastsPageElms

@allure.feature("Toasts")
@allure.story("Проверка работы с тостами")
@allure.title("Тест: Отображение и поведение тостов")
def test_toasts_page_open(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_TOASTS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ToastsPageElms()



    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    initial_count = page.text_content(elms.TOAST_COUNT)
    assert initial_count == "Toasts shown: 0", f"Некорректный начальный счётчик: {initial_count}"

    # 4. Проверка поля длительности
    duration_value = page.locator(elms.DURATION_INPUT).get_attribute("value")
    assert duration_value == "3000", f"Значение длительности по умолчанию некорректно: {duration_value}"

    # 5. Сценарий: Показать тост успеха
    page.click(elms.SUCCESS_TOAST_BUTTON)
    page.wait_for_timeout(1000)  # Ждём появления тоста

    success_toast = page.locator("//div[contains(@class, 'toast-success')]")
    assert success_toast.is_visible(), "Тост успеха не отображается"
    success_message = success_toast.locator(elms.TOAST_MESSAGE).text_content()
    assert success_message == "Saved successfully", f"Сообщение тоста успеха некорректно: {success_message}"

    # Обновляем счётчик
    new_count = page.text_content(elms.TOAST_COUNT)
    assert new_count == "Toasts shown: 1", f"Счётчик не обновился: {new_count}"

    # 6. Сценарий: Показать тост ошибки
    page.click(elms.ERROR_TOAST_BUTTON)
    page.wait_for_timeout(1000)

    error_toast = page.locator("//div[contains(@class, 'toast-error')]")
    assert error_toast.is_visible(), "Тост ошибки не отображается"
    error_message = error_toast.locator(elms.TOAST_MESSAGE).text_content()
    assert error_message == "Something went wrong", f"Сообщение тоста ошибки некорректно: {error_message}"

    final_count = page.text_content(elms.TOAST_COUNT)
    assert final_count == "Toasts shown: 2", f"Финальный счётчик некорректен: {final_count}"

    # 7. Сценарий: Закрыть тост
    close_button = error_toast.locator(elms.TOAST_CLOSE_BUTTON)
    close_button.click()
    page.wait_for_timeout(500)
    assert not error_toast.is_visible(), "Тост не закрылся после клика"

    # 8. Сценарий: Изменить длительность и показать инфо‑тост
    page.fill(elms.DURATION_INPUT, "1000")  # Устанавливаем короткую длительность
    page.click(elms.INFO_TOAST_BUTTON)
    page.wait_for_timeout(2000)  # Ждём исчезновения тоста

    info_toast = page.locator("//div[contains(@class, 'toast-info')]")
    assert info_toast.is_visible(), "Инфо‑тост не отображается"
    info_message = info_toast.locator(elms.TOAST_MESSAGE).text_content()
    assert info_message == "Here is some information", f"Сообщение инфо‑тоста некорректно: {info_message}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 9. Фиксация результата
    allure.attach(
        f"Начальный счётчик: {initial_count}\n"
        f"После тоста успеха: {new_count}\n"
        f"После тоста ошибки: {final_count}\n"
        f"Тосты корректно отображаются и закрываются\n"
        f"Длительность настраивается: {page.locator(elms.DURATION_INPUT).get_attribute('value')}",
        name="Детали проверки Toasts",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/toasts_page.png")
    allure.attach.file(
        "./screenshots/toasts_page.png",
        name="Toasts Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )