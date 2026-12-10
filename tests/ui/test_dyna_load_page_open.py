# tests/ui/test_dyna_cont_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_load_page import DynaLoadPageElms, DynaLoadPage


@allure.feature("Dynamic Loading")
@allure.story("Example 2: Element rendered after the fact")
@allure.title("Тест: Проверка рендера нового элемента (Example 2)")
def test_dynamic_load_example_2(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_DYNALOAD)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = DynaLoadPageElms()

    # 1. Переход на страницу Example 2
    page.goto(DynaLoadPage.url_ex2)
    page.wait_for_load_state("networkidle")

    # 2. Проверка начального состояния
    assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.BTN_START_EX2).is_visible(), "Кнопка Start не видна"

    # Элемент результата еще не существует в DOM
    assert not page.locator(elms.RESULT_EX2).is_visible(), "Элемент результата не должен существовать до клика"

    # 3. Действие: Клик по кнопке
    page.locator(elms.BTN_START_EX2).click()

    # 4. Проверка появления индикатора загрузки
    page.locator(elms.LOADING_INDICATOR_EX2).wait_for(state="visible", timeout=2000)

    # 5. Ждем появления элемента в DOM (он рендерится через JS)
    # В Example 2 элемент появляется после скрытия лоадера
    page.locator(elms.RESULT_EX2).wait_for(state="visible", timeout=6000)

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Финальная проверка
    assert page.locator(elms.RESULT_EX2).is_visible(), "Результат 'Hello World!' не был отрендерен"
    assert page.locator(elms.RESULT_EX2).inner_text() == "Hello World!", "Текст результата неверный"

    # 7. Отчет
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус: УСПЕХ\n"
        f"Текст результата: {page.locator(elms.RESULT_EX2).inner_text()}",
        name="Детали теста Example 2",
        attachment_type=allure.attachment_type.TEXT
    )