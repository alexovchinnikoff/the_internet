# tests/ui/test_subdir_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.subdir_page import SubdirPageElms

@allure.feature("Subdirectories")
@allure.story("Проверка навигации по поддиректориям")
@allure.title("Тест: Навигация по поддиректориям")
def test_subdirectories_navigation(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SUBDIR)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SubdirPageElms()

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка текущего местоположения
    assert page.locator(elms.CURRENT_LOCATION_LABEL).is_visible(), "Метка текущего местоположения не видна"
    assert page.locator(elms.CURRENT_LOCATION_PATH).is_visible(), "Путь текущего местоположения не виден"

    # 4. Проверка списка поддиректорий
    assert page.locator(elms.SUBDIR_LIST).is_visible(), "Список поддиректорий не виден"

    # 5. Проверка ссылок на поддиректории
    subdir_one_link = page.locator(elms.SUBDIR_ONE_LINK)
    subdir_two_link = page.locator(elms.SUBDIR_TWO_LINK)

    assert subdir_one_link.is_visible(), "Ссылка на /subdirectories/one не видна"
    assert subdir_two_link.is_visible(), "Ссылка на /subdirectories/two не видна"

    # Проверка путей в ссылках
    assert page.locator(elms.SUBDIR_ONE_PATH).is_visible(), "Путь /subdirectories/one не виден в ссылке"
    assert page.locator(elms.SUBDIR_TWO_PATH).is_visible(), "Путь /subdirectories/two не виден в ссылке"

    # 6. Сценарий: Переход по ссылке на первую поддиректорию
    page.click(elms.SUBDIR_ONE_LINK)
    page.wait_for_load_state("networkidle")
    assert "/subdirectories/one" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/subdirectories/one', получен: {page.url}"
    page.go_back()
    page.wait_for_load_state("networkidle")

    # 7. Сценарий: Переход по ссылке на вторую поддиректорию
    page.click(elms.SUBDIR_TWO_LINK)
    page.wait_for_load_state("networkidle")
    assert "/subdirectories/two" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/subdirectories/two', получен: {page.url}"
    page.go_back()
    page.wait_for_load_state("networkidle")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Заголовок: {page.text_content(elms.PAGE_HEADER)}\n"
        f"Текущий путь: {page.text_content(elms.CURRENT_LOCATION_PATH)}\n"
        f"Ссылки на поддиректории найдены и проверены\n"
        f"Переходы по ссылкам выполнены успешно",
        name="Детали проверки Subdirectories",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/subdir_page.png")
    allure.attach.file(
        "./screenshots/subdir_page.png",
        name="Subdirectories Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )