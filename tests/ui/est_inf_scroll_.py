# tests/ui/test_inf_scroll_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.inf_scroll_page import InfScrollPageElms, InfScrollPage

@allure.feature("Infinite Scroll")
@allure.story("Проверка работы бесконечной прокрутки")
@allure.title("Тест: Контейнер прокрутки и ссылка 'next page'")
def test_infinite_scroll_structure(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_INFSCROLL)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = InfScrollPageElms()

    # 1. Переход на страницу
    page.goto(InfScrollPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Infinite Scroll' не виден"

    # 3. Проверка контейнера прокрутки
    scroll_container = page.locator(elms.SCROLL_CONTAINER)
    assert scroll_container.is_visible(), "Контейнер прокрутки не виден"

    # 4. Проверка ссылки 'next page'
    next_link = page.locator(elms.NEXT_PAGE_LINK)
    assert next_link.is_visible(), "Ссылка 'next page' не видна"
    assert "/infinite_scroll/1" in next_link.get_attribute("href"), "У ссылки неверный href"

    # 5. Проверка наличия элементов внутри контейнера
    paragraphs = page.locator(elms.PARAS)
    para_count = paragraphs.count()
    assert para_count > 0, f"В контейнере прокрутки нет элементов. Найдено: {para_count}"

    print(f"✅ В контейнере прокрутки найдено {para_count} элементов")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Контейнер прокрутки виден: {scroll_container.is_visible()}\n"
        f"Ссылка 'next page' видна: {next_link.is_visible()}\n"
        f"Количество элементов: {para_count}\n"
        f"Статус теста: УСПЕХ",
        name="Детали проверки бесконечной прокрутки",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/inf_scroll_page.png")
    allure.attach.file(
        "./screenshots/inf_scroll_page.png",
        name="Infinite Scroll Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )