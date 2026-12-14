# tests/ui/test_status_codes_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.status_codes_page import StatusCodesPageElms

@allure.feature("Status Codes")
@allure.story("Проверка страницы со списком HTTP статус‑кодов")
@allure.title("Тест: Ссылки на статус‑коды и переход к ним")
def test_status_codes_navigation(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_STATUSCODES)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = StatusCodesPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/status_codes")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка ссылки на документацию IANA
    iana_link = page.locator(elms.IANA_STATUS_CODES_LINK)
    assert iana_link.is_visible(), "Ссылка на IANA не видна"
    assert iana_link.get_attribute("href") == "http://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml", "URL ссылки IANA некорректен"

    # 4. Проверка списка статус‑кодов
    status_codes_list = page.locator(elms.STATUS_CODES_LIST)
    assert status_codes_list.is_visible(), "Список статус‑кодов не виден"

    # 5. Проверка отдельных ссылок на статус‑коды
    status_code_links = [
        (elms.STATUS_200_LINK, "200"),
        (elms.STATUS_301_LINK, "301"),
        (elms.STATUS_404_LINK, "404"),
        (elms.STATUS_500_LINK, "500"),
    ]

    for link_locator, code in status_code_links:
        link = page.locator(link_locator)
        assert link.is_visible(), f"Ссылка на статус {code} не видна"
        href = link.get_attribute("href")
        assert href == f"https://the-internet.herokuapp.com/status_codes/{code}", f"URL ссылки {code} некорректен: {href}"

    # 6. Сценарий: Переход по каждой ссылке и проверка статус‑кода
    results = []
    for link_locator, code in status_code_links:
        page.click(link_locator)
        page.wait_for_load_state("networkidle")
        current_url = page.url
        expected_url = f"https://the-internet.herokuapp.com/status_codes/{code}"
        assert current_url == expected_url, f"Переход на {code} неудачен: ожидался {expected_url}, получен {current_url}"
        results.append(f"Статус {code}: URL корректен — {current_url}")
        page.go_back()  # Возвращаемся на главную страницу статус‑кодов
        page.wait_for_load_state("networkidle")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Все ссылки на статус‑коды найдены:\n"
        f"200: {results[0]}\n"
        f"301: {results[1]}\n"
        f"404: {results[2]}\n"
        f"500: {results[3]}\n"
        f"Ссылка на IANA доступна: {iana_link.get_attribute('href')}",
        name="Детали проверки Status Codes",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/status_codes_page.png")
    allure.attach.file(
        "./screenshots/status_codes_page.png",
        name="Status Codes Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )