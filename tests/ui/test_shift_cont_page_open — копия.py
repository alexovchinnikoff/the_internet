# tests/ui/test_shift_cont_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.shift_cont_page import ShiftContPageElms


@allure.feature("Shifting Content")
@allure.story("Проверка навигации по примерам сдвига контента")
@allure.title("Тест: Структура страницы Shifting Content и валидация ссылок")
def test_shifting_content_structure(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SHIFTCONT)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ShiftContPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/shifting_content")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка наличия всех ссылок-примеров
    assert page.locator(elms.EXAMPLE_1_MENU).is_visible(), "Ссылка на Example 1 (Menu) не найдена"
    assert page.locator(elms.EXAMPLE_2_IMAGE).is_visible(), "Ссылка на Example 2 (Image) не найдена"
    assert page.locator(elms.EXAMPLE_3_LIST).is_visible(), "Ссылка на Example 3 (List) не найдена"

    # 4. Сценарий: Проверка перехода по первой ссылке (Menu)
    # Сохраняем текущий URL для возврата
    current_url = page.url

    page.click(elms.EXAMPLE_1_MENU)
    page.wait_for_load_state("networkidle")

    # Проверяем, что URL изменился и ведет на целевую страницу
    assert "/shifting_content/menu" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/shifting_content/menu', получен: {page.url}"

    # Возвращаемся назад
    page.go_back()
    page.wait_for_load_state("networkidle")
    assert page.url == current_url, "Не вернулись на исходную страницу"

    # 5. Сценарий: Проверка перехода по второй ссылке (Image)
    page.click(elms.EXAMPLE_2_IMAGE)
    page.wait_for_load_state("networkidle")

    assert "/shifting_content/image" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/shifting_content/image', получен: {page.url}"

    page.go_back()
    page.wait_for_load_state("networkidle")

    # 6. Сценарий: Проверка перехода по третьей ссылке (List)
    page.click(elms.EXAMPLE_3_LIST)
    page.wait_for_load_state("networkidle")

    assert "/shifting_content/list" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/shifting_content/list', получен: {page.url}"

    page.go_back()
    page.wait_for_load_state("networkidle")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Все ссылки найдены и ведут на корректные страницы.\n"
        f"Проверены переходы для Menu, Image и List.",
        name="Детали проверки Shifting Content",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/shift_cont_page.png")
    allure.attach.file(
        "./screenshots/shift_cont_page.png",
        name="Shifting Content Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )