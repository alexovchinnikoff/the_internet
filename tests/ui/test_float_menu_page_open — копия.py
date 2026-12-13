# tests/ui/test_float_menu_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.float_menu_page import FloatMenuPageElms, FloatMenuPage

@allure.feature("Floating Menu")
@allure.story("Проверка плавающего меню и его ссылок")
@allure.title("Тест: Структура и видимость плавающего меню")
def test_floating_menu_structure_and_links(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FLOATMENU)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FloatMenuPageElms()

    # 1. Переход на страницу
    page.goto(FloatMenuPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Floating Menu' не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Текст описания не виден"

    # 3. Проверяем контейнер меню и список пунктов
    menu_container = page.locator(elms.MENU_CONTAINER)
    menu_list = page.locator(elms.MENU_LIST)

    assert menu_container.is_visible(), "Контейнер меню не виден"
    assert menu_list.is_visible(), "Список пунктов меню не виден"

    # 4. Проверяем все ссылки в меню
    all_links = page.locator(elms.ALL_MENU_LINKS)
    link_count = all_links.count()
    assert link_count == 4, f"Ожидалось 4 ссылки, но найдено {link_count}"

    # Собираем тексты ссылок для проверки
    link_texts = [link.inner_text() for link in all_links.all()]
    expected_texts = ["Home", "News", "Contact", "About"]
    assert sorted(link_texts) == sorted(expected_texts), f"Тексты ссылок не совпадают: {link_texts}"

    # 5. Проверяем отдельные ссылки по тексту
    assert page.locator(elms.HOME_LINK_IN_MENU).is_visible(), "Ссылка 'Home' не видна"
    assert page.locator(elms.NEWS_LINK_IN_MENU).is_visible(), "Ссылка 'News' не видна"
    assert page.locator(elms.CONTACT_LINK_IN_MENU).is_visible(), "Ссылка 'Contact' не видна"
    assert page.locator(elms.ABOUT_LINK_IN_MENU).is_visible(), "Ссылка 'About' не видна"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Количество ссылок: {link_count}\n"
        f"Тексты ссылок: {link_texts}\n"
        f"Статус: УСПЕХ",
        name="Детали проверки плавающего меню",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/float_menu_page.png")
    allure.attach.file(
        "./screenshots/float_menu_page.png",
        name="Floating Menu Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )