# tests/ui/test_redirect_link_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.radio_buttons_page import RadioButtonsPageElms

@allure.feature("Radio Buttons")
@allure.story("Работа с группами радио‑кнопок")
@allure.title("Тест: Выбор и обновление результата")
def test_radio_buttons(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_RADBUT)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = RadioButtonsPageElms()


    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка начального состояния
    initial_result = page.text_content(elms.RESULT_TEXT)
    assert initial_result == "Color: blue, Sport: none", f"Некорректный начальный результат: {initial_result}"
    assert page.locator(elms.BLUE_RADIO).is_checked(), "Blue radio не отмечена по умолчанию"

    # 4. Сценарий: Смена цвета
    page.click(elms.RED_RADIO)
    page.wait_for_selector(elms.RESULT_TEXT, state="visible")
    result_after_color_change = page.text_content(elms.RESULT_TEXT)
    assert "Color: red" in result_after_color_change, f"Цвет не обновился: {result_after_color_change}"

    page.click(elms.GREEN_RADIO)
    page.wait_for_selector(elms.RESULT_TEXT, state="visible")
    result_after_green = page.text_content(elms.RESULT_TEXT)
    assert "Color: green" in result_after_green, f"Цвет не обновился до green: {result_after_green}"

    # 5. Сценарий: Выбор спорта
    page.click(elms.FOOTBALL_RADIO)
    page.wait_for_selector(elms.RESULT_TEXT, state="visible")
    result_after_sport = page.text_content(elms.RESULT_TEXT)
    assert "Sport: football" in result_after_sport, f"Спорт не обновился: {result_after_sport}"

    page.click(elms.TENNIS_RADIO)
    page.wait_for_selector(elms.RESULT_TEXT, state="visible")
    result_after_tennis = page.text_content(elms.RESULT_TEXT)
    assert "Sport: tennis" in result_after_tennis, f"Спорт не обновился до tennis: {result_after_tennis}"

    # 6. Проверка недоступности Hockey radio
    assert page.locator(elms.HOCKEY_RADIO).is_disabled(), "Hockey radio должна быть отключена"
    # Попытка кликнуть на отключённую кнопку не должна менять результат
    page.click(elms.HOCKEY_RADIO)  # Клик по отключённой кнопке
    page.wait_for_timeout(500)
    final_result = page.text_content(elms.RESULT_TEXT)
    assert "Sport: tennis" in final_result, "Выбор отключённой кнопки изменил результат"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Начальный результат: {initial_result}\n"
        f"После выбора Red: {result_after_color_change}\n"
        f"После выбора Green: {result_after_green}\n"
        f"После выбора Football: {result_after_sport}\n"
        f"После выбора Tennis: {result_after_tennis}\n"
        f"Hockey radio отключена: {page.locator(elms.HOCKEY_RADIO).is_disabled()}\n"
        f"Финальный результат: {final_result}",
        name="Детали проверки Radio Buttons",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/radio_buttons_page.png")
    allure.attach.file(
        "./screenshots/radio_buttons_page.png",
        name="Radio Buttons Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )