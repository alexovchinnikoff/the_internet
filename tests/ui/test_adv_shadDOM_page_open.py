# tests/ui/test_adv_shadDOM_page_open.py
import allure
from playwright.sync_api import Page
from pages.shad_dom_page import ShadDomPageElms

@allure.feature("Shadow DOM")
@allure.story("Проверка Web Components и Shadow DOM")
@allure.title("Тест: Работа с Shadow DOM и кастомными элементами")
def test_shadow_dom_interaction(page: Page):
    elms = ShadDomPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/simple_template")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка наличия шаблона (он не рендерится в DOM, но существует в коде)
    assert page.locator(elms.TEMPLATE).is_visible(), "Шаблон не найден"

    # 4. Проверка количества кастомных элементов
    count = page.locator(elms.CUSTOM_ELEMENT).count()
    assert count == 2, f"Ожидается 2 кастомных элемента, найдено: {count}"

    # 5. Сценарий: Проверка содержимого слотов (Light DOM)
    first_span_text = page.text_content(elms.FIRST_SLOT_CONTENT)
    assert first_span_text == "Let's have some different text!", f"Текст первого слота некорректен: {first_span_text}"

    second_ul_items = page.locator(elms.SECOND_SLOT_CONTENT).locator("li").all_text_contents()
    assert second_ul_items == ["Let's have some different text!", "In a list!"], f"Список второго слота некорректен: {second_ul_items}"

    # 6. Сценарий: Доступ к элементам внутри Shadow DOM
    # Получаем текст параграфа внутри Shadow DOM первого элемента
    first_shadow_text = page.evaluate(
        """(element) => {
            const shadow = element.shadowRoot;
            return shadow.querySelector('p').innerText;
        }""",
        page.locator(elms.FIRST_CUSTOM_ELEMENT).first
    )
    assert first_shadow_text == "Let's have some different text!", f"Текст в Shadow DOM некорректен: {first_shadow_text}"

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