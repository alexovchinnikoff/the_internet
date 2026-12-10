# tests/ui/test_large_deep_dom_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.local_tz_page import LocalTZPageElms

@allure.feature("Locale & Time Zone")
@allure.story("Проверка локализации и форматирования данных")
@allure.title("Тест: Отображение локали и форматирование чисел/дат")
def test_locale_tz_display(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_LOCALTZ)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = LocalTZPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/locale")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка приветствия от сервера
    greeting = page.text_content(elms.GREETING_TEXT)
    assert greeting in ["Hello!", "¡Hola!", "Hallo!", "Bonjour!", "こんにちは！"], \
        f"Некорректное приветствие: {greeting}"

    # 4. Проверка языка сервера
    server_lang = page.text_content(elms.SERVER_LANGUAGE_VALUE)
    assert server_lang != "", "Язык сервера не определён"

    # 5. Проверка ссылок переключения языка
    lang_links = page.locator(elms.LANGUAGE_LINKS).count()
    assert lang_links == 5, f"Ожидается 5 ссылок на языки, найдено: {lang_links}"

    # 6. Проверка данных браузера (таблица)
    assert page.locator(elms.BROWSER_LOCALE_TABLE).is_visible(), "Таблица локали браузера не видна"

    browser_lang = page.text_content(elms.BROWSER_LANGUAGE_VALUE)
    assert browser_lang != "", "Язык браузера не определён"

    timezone = page.text_content(elms.TIMEZONE_VALUE)
    assert timezone != "", "Часовой пояс не определён"

    formatted_date = page.text_content(elms.DATE_VALUE)
    assert formatted_date != "", "Дата не отформатирована"

    formatted_number = page.text_content(elms.NUMBER_VALUE)
    assert formatted_number != "", "Число не отформатировано"

    formatted_price = page.text_content(elms.PRICE_VALUE)
    assert formatted_price != "", "Цена не отформатирована"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Язык сервера: {server_lang}\n"
        f"Язык браузера: {browser_lang}\n"
        f"Часовой пояс: {timezone}\n"
        f"Отформатированная дата: {formatted_date}\n"
        f"Отформатированное число: {formatted_number}\n"
        f"Отформатированная цена: {formatted_price}",
        name="Детали проверки Locale & Time Zone",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/locale_tz_page.png")
    allure.attach.file(
        "./screenshots/locale_tz_page.png",
        name="Locale & Time Zone Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )