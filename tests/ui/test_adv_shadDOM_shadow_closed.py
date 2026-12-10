# tests/ui/test_adv_shadDOM_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.shad_dom_page import ShadDomPageElms


@allure.feature("Shadow DOM")
@allure.story("Проверка Web Components и Shadow DOM")
@allure.title("Тест: Работа с Shadow DOM и кастомными элементами")
def test_shadow_dom_interaction(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ShadDomPageElms()

    # 6. Сценарий: Доступ к элементам внутри Shadow DOM

    # Получаем текст параграфа внутри Shadow DOM второго элемента
    second_shadow_text = page.evaluate(
        """(element) => {
            const shadow = element.shadowRoot;
            return shadow.querySelector('p').innerText;
        }""",
        page.locator(elms.SECOND_CUSTOM_ELEMENT).first
    )
    # Здесь будет текст списка, так как в слот передан <ul>, а не текст
    assert "In a list!" in second_shadow_text, f"Некорректное содержимое Shadow DOM для второго элемента: {second_shadow_text}"

    # 7. Фиксация результата
    allure.attach(
        f"Количество кастомных элементов: {count}\n"
        f"Текст первого слота: {first_span_text}\n"
        f"Элементы второго слота: {second_ul_items}\n"
        f"Текст в Shadow DOM (первый элемент): {first_shadow_text}\n"
        f"Текст в Shadow DOM (второй элемент): {second_shadow_text}",
        name="Детали проверки Shadow DOM",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/shad_dom_page.png")
    allure.attach.file(
        "./screenshots/shad_dom_page.png",
        name="Shadow DOM Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )