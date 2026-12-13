# tests/ui/test_multi_window_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.multi_window_page import NewWindowPageElms

@allure.feature("Opening a new window")
@allure.story("Открытие нового окна по ссылке")
@allure.title("Тест: Открытие нового окна через ссылку с target='_blank'")
def test_open_new_window(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_MULTIWINDOW)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = NewWindowPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/windows")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка наличия ссылки для открытия нового окна
    assert page.locator(elms.NEW_WINDOW_LINK).is_visible(), "Ссылка для открытия нового окна не видна"

    # 4. Получение текущей страницы (родительской)
    parent_page = page

    # 5. Клик по ссылке — открывается новое окно
    with page.expect_popup() as popup_info:  # Ожидаем появление нового окна
        page.click(elms.NEW_WINDOW_LINK)

    # 6. Получение ссылки на новое окно
    new_page = popup_info.value
    new_page.wait_for_load_state("networkidle")  # Ждём полной загрузки нового окна

    # 7. Проверка URL нового окна
    new_url = new_page.url
    expected_url = "https://the-internet.herokuapp.com/windows/new"
    assert new_url == expected_url, f"Ожидался URL: {expected_url}, но получен: {new_url}"

    # 8. Проверка заголовка в новом окне
    new_page_title = new_page.title()
    assert "New Window" in new_page_title, f"Заголовок нового окна некорректен: {new_page_title}"

    # 9. Закрытие нового окна
    new_page.close()

    # 10. Возврат на родительскую страницу
    parent_page.bring_to_front()  # Переводим родительскую страницу на передний план

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 11. Фиксация результата
    allure.attach(
        f"Родительская страница: {parent_page.url}\n"
        f"Новое окно: URL = {new_url}, Заголовок = {new_page_title}\n"
        f"Сценарий выполнен успешно: ссылка открыла новое окно",
        name="Детали проверки Opening a new window",
        attachment_type=allure.attachment_type.TEXT
    )

    parent_page.screenshot(path="./screenshots/new_window_page.png")
    allure.attach.file(
        "./screenshots/new_window_page.png",
        name="New Window Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )