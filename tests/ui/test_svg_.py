# tests/ui/test_svg_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.svg_page import SvgPageElms

@allure.feature("SVG")
@allure.story("Работа с SVG‑элементами: бары и круг")
@allure.title("Тест: Взаимодействие с SVG‑диаграммой")
def test_svg_interaction(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SVG)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SvgPageElms()

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния SVG
    assert page.locator(elms.SVG_CONTAINER).is_visible(), "SVG‑контейнер не виден"
    assert page.locator(elms.SVG_TITLE).text_content() == "Fruit sales", "Заголовок SVG некорректен"
    assert page.locator(elms.RESULT_TEXT).text_content() == "Nothing selected", "Начальный текст результата некорректен"

    # 4. Сценарий: Выбор бара «Apples»
    page.click(elms.BAR_APPLES)
    page.wait_for_timeout(300)  # Ждём обновления цвета и текста

    result_after_apples = page.text_content(elms.RESULT_TEXT)
    assert "Selected Apples" in result_after_apples, f"Бар 'Apples' не выбран: {result_after_apples}"
    assert page.locator(elms.BAR_APPLES).get_attribute("fill") == "#f55524", "Цвет бара 'Apples' не изменился"

    # 5. Сценарий: Выбор бара «Bananas»
    page.click(elms.BAR_BANANAS)
    page.wait_for_timeout(300)

    result_after_bananas = page.text_content(elms.RESULT_TEXT)
    assert "Selected Bananas" in result_after_bananas, f"Бар 'Bananas' не выбран: {result_after_bananas}"
    assert page.locator(elms.BAR_BANANAS).get_attribute("fill") == "#f55524", "Цвет бара 'Bananas' не изменился"

    # 6. Сценарий: Переключение цвета круга
    page.click(elms.TOGGLE_CIRCLE)
    page.wait_for_timeout(300)

    circle_fill_after_click = page.locator(elms.TOGGLE_CIRCLE).get_attribute("fill")
    circle_label_after_click = page.text_content(elms.CIRCLE_LABEL)
    result_after_circle = page.text_content(elms.RESULT_TEXT)

    assert circle_fill_after_click == "#961001", "Цвет круга не изменился на красный"
    assert circle_label_after_click == "Clicked", "Текст метки круга не обновился"
    assert "Circle is red" in result_after_circle, "Результат переключения круга некорректен"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Начальный результат: {page.text_content(elms.RESULT_TEXT)}\n"
        f"После выбора 'Apples': {result_after_apples}\n"
        f"После выбора 'Bananas': {result_after_bananas}\n"
        f"Цвет круга после клика: {circle_fill_after_click}\n"
        f"Текст метки круга: {circle_label_after_click}\n"
        f"Результат переключения: {result_after_circle}",
        name="Детали проверки SVG",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/svg_page.png")
    allure.attach.file(
        "./screenshots/svg_page.png",
        name="SVG Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )