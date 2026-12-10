# tests/ui/test_entry_ad_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.entry_ad_page import EntryAdPageElms, EntryAdPage

@allure.feature("Entry Ad")
@allure.story("Проверка модального окна при загрузке страницы")
@allure.title("Тест: Повторный запуск и закрытие рекламы")
def test_entry_ad_re_enable_and_close(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_ENTRYAD)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = EntryAdPageElms()

    # 1. Переход на страницу
    page.goto(EntryAdPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка начального состояния
    assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.DESCRIPTION).is_visible(), "Описание не видно"

    # Проверяем, что модалка изначально скрыта
    modal_container = page.locator(elms.MODAL_CONTAINER)
    assert modal_container.is_visible() is False, "Модалка должна быть скрыта при загрузке"
    assert "none" in modal_container.get_attribute("style"), "Стиль модалки должен содержать 'none'"

    # 3. Повторный запуск рекламы
    page.locator(elms.RE_ENABLE_LINK).click()
    page.wait_for_timeout(1000)  # Ждём появления модалки

    # 4. Проверка появления модалки
    assert modal_container.is_visible(), "Модалка не появилась после клика по ссылке повторного запуска"
    assert page.locator(elms.MODAL_TITLE).is_visible(), "Заголовок модалки не виден"
    assert page.locator(elms.MODAL_BODY).is_visible(), "Тело модалки не видно"

    # 5. Закрытие модалки (клик по кнопке "Close")
    page.locator(elms.MODAL_CLOSE_BTN).click()
    page.wait_for_timeout(500)

    # 6. Проверка, что модалка снова скрыта
    assert modal_container.is_visible() is False, "Модалка не закрылась после клика по кнопке 'Close'"
    assert "none" in modal_container.get_attribute("style"), "Стиль модалки должен снова содержать 'none'"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус модалки: {'Видима' if modal_container.is_visible() else 'Скрыта'}\n"
        f"Стиль модалки: {modal_container.get_attribute('style')}",
        name="Детали проверки Entry Ad",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/entry_ad_page.png")
    allure.attach.file(
        "./screenshots/entry_ad_page.png",
        name="Entry Ad Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )