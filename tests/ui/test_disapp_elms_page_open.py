# tests/ui/test_disapp_elms_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms


@allure.feature("Навигация и отображение страницы")
@allure.story("Проверка открытия страницы DisApp Elms")
@allure.title("Тест: Открытие страницы DisApp Elms и валидация контента")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу DisApp Elms; "
    "2) корректность URL; "
    "3) видимость ключевых элементов (заголовок, текст); "
    "4) наличие и видимость навигационных ссылок (Home, About, Contact, Portfolio); "
    "5) соответствие количества ссылок ожидаемому диапазону."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_disapp_elms_page_open(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы и подготовка к переходу"):
        user.open_page(MainPage.url)
        # Ждём полной загрузки сети перед взаимодействием
        page.wait_for_load_state("networkidle")
        # Убеждаемся, что ссылка для перехода доступна
        page.wait_for_selector(MainPageElms.LINK_DISAPPELMS)

    with allure.step("2. Переход на страницу DisApp Elms"):
        user.click_element(MainPageElms.LINK_DISAPPELMS)
        # Ждём загрузки целевой страницы и появления ключевых элементов
        page.wait_for_load_state("networkidle")
        elms = DisAppElmsPageElms()
        page.wait_for_selector(elms.PAGE_HEADER)

    with allure.step("3. Локализация элементов страницы"):
        page_header = page.locator(elms.PAGE_HEADER)
        page_text = page.locator(elms.PAGE_TEXT)
        href_home = page.locator(elms.HREF_HOME)
        href_about = page.locator(elms.HREF_ABOUT)
        href_contact = page.locator(elms.HREF_CONTACT)
        href_portfolio = page.locator(elms.HREF_PORTFOLIO)
        hrefs = page.locator(elms.HREFS)

    with allure.step("4. Проверка URL страницы"):
        assert "/disappearing_elements" in page.url, "URL не содержит ожидаемый путь '/disappearing_elements'"

    with allure.step("5. Проверка видимости основного контента"):
        assert page_header.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал"
        assert page_text.is_visible(), "Основной текст страницы отсутствует — контент не отображается"

    with allure.step("6. Проверка видимости навигационных ссылок"):
        assert href_home.is_visible(), "Ссылка 'Home' не видна"
        assert href_about.is_visible(), "Ссылка 'About' не видна"
        assert href_contact.is_visible(), "Ссылка 'Contact' не видна"
        assert href_portfolio.is_visible(), "Ссылка 'Portfolio' не видна"

    with allure.step("7. Проверка количества навигационных ссылок"):
        count = hrefs.count()
        assert count == 4 or count == 5, f"Количество ссылок ({count}) не соответствует ожидаемому диапазону (4 или 5)"

    with allure.step("8. Фиксация результата (скриншот)"):
        # Используем относительный путь для переносимости теста (CI/CD, другие машины)
        screenshot_path = "./screenshots/open_dissapp_elms_page_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="open_dissapp_elms_page_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Добавляем текстовую информацию в отчёт Allure для удобства анализа
    allure.attach(
        f"URL: {page.url}\n"
        f"Заголовок: {page_header.inner_text()}\n"
        f"Количество ссылок: {hrefs.count()}",
        name="Детали страницы",
        attachment_type=allure.attachment_type.TEXT
    )