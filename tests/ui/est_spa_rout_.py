# tests/ui/test_spa_rout_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.spa_rout_page import SpaRoutPageElms

@allure.feature("SPA Routing")
@allure.story("Проверка SPA‑навигации без перезагрузки страницы")
@allure.title("Тест: SPA‑маршрутизация и работа History API")
def test_spa_routing(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SPAROUT)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SpaRoutPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/spa_routing")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    initial_title = page.text_content(elms.VIEW_TITLE)
    initial_text = page.text_content(elms.VIEW_TEXT)
    assert initial_title == "Home", f"Ожидался заголовок 'Home', но получен: {initial_title}"
    assert initial_text == "Welcome to the single-page app.", f"Текст некорректен: {initial_text}"
    assert page.locator(elms.HOME_LINK).has_attribute("aria-current", "page"), "Домашняя ссылка не отмечена как текущая"

    # 4. Сценарий: Переход на страницу 'About'
    page.click(elms.ABOUT_LINK)
    page.wait_for_selector(elms.VIEW_TITLE, state="visible")

    about_title = page.text_content(elms.VIEW_TITLE)
    about_text = page.text_content(elms.VIEW_TEXT)
    assert about_title == "About", f"Заголовок страницы 'About' некорректен: {about_title}"
    assert about_text == "This view was drawn by JavaScript.", f"Текст страницы 'About' некорректен: {about_text}"
    assert page.locator(elms.ABOUT_LINK).has_attribute("aria-current", "page"), "Ссылка 'About' не отмечена как текущая"

    # 5. Сценарий: Использование кнопки «Назад» браузера
    page.go_back()
    page.wait_for_selector(elms.VIEW_TITLE, state="visible")

    back_title = page.text_content(elms.VIEW_TITLE)
    assert back_title == "Home", f"После нажатия 'Назад' заголовок некорректен: {back_title}"

    # 6. Сценарий: Переход на 'Contact' и проверка URL
    page.click(elms.CONTACT_LINK)
    page.wait_for_selector(elms.VIEW_TITLE, state="visible")

    contact_title = page.text_content(elms.VIEW_TITLE)
    current_url = page.url
    assert contact_title == "Contact", f"Заголовок страницы 'Contact' некорректен: {contact_title}"
    assert "/spa/contact" in current_url, f"URL не содержит '/spa/contact': {current_url}"

    # 7. Проверка счётчика навигаций
    navigations_text = page.text_content(elms.PAGE_LOADS)
    assert "views shown without a reload" in navigations_text, f"Счётчик навигаций некорректен: {navigations_text}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Начальный заголовок: {initial_title}\n"
        f"Заголовок 'About': {about_title}\n"
        f"Заголовок после 'Назад': {back_title}\n"
        f"Заголовок 'Contact': {contact_title}\n"
        f"Текущий URL: {current_url}\n"
        f"Счётчик навигаций: {navigations_text}",
        name="Детали проверки SPA Routing",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/spa_rout_page.png")
    allure.attach.file(
        "./screenshots/spa_rout_page.png",
        name="SPA Routing Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )