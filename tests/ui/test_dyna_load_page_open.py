# tests/ui/test_dyna_cont_page_open.py
import allure
from playwright.sync_api import Page
from pages.dyna_load_page import DynaLoadPageElms, DynaLoadPage


@allure.feature("Dynamic Loading")
@allure.story("Example 2: Element rendered after the fact")
@allure.title("Тест: Проверка рендера нового элемента (Example 2)")
def test_dynamic_load_example_2(page: Page):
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