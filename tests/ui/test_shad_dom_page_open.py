# tests/ui/test_shad_dom_page_open.py
import allure
from playwright.sync_api import Page
from pages.simple_template_page import SimpleTemplatePageElms

@allure.feature("Simple Template with Web Components")
@allure.story("Работа с кастомными элементами и слотами")
@allure.title("Тест: Проверка Web Component и слотов")
def test_simple_template(page: Page):
    elms = SimpleTemplatePageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/simple_template")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка наличия шаблона
    assert page.locator(elms.TEMPLATE_ELEMENT).is_visible(), "Шаблон не найден"
    assert page.locator(elms.TEMPLATE_STYLE).is_visible(), "Стиль внутри шаблона не найден"
    assert page.locator(elms.TEMPLATE_PARAGRAPH).is_visible(), "Параграф внутри шаблона не найден"
    assert page.locator(elms.TEMPLATE_SLOT).is_visible(), "Слот внутри шаблона не найден"

    # 4. Проверка создания кастомных элементов
    custom_elements_count = page.locator(elms.CUSTOM_ELEMENT).count()
    assert custom_elements_count == 2, f"Ожидается 2 кастомных элемента, найдено: {custom_elements_count}"

    # 5. Сценарий: Проверка первого кастомного элемента (со <span>)
    first_element_text = page.text_content(elms.FIRST_SLOT_CONTENT)
    assert first_element_text == "Let's have some different text!", f"Текст первого элемента некорректен: {first_element_text}"

    # 6. Сценарий: Проверка второго кастомного элемента (с <ul>)
    second_element_list_items = page.locator(elms.SECOND_SLOT_CONTENT).all_text_contents()
    expected_items = ["Let's have some different text!", "In a list!"]
    assert second_element_list_items == expected_items, f"Элементы списка некорректны: {second_element_list_items}"

    # 7. Проверка отображения в Shadow DOM
    shadow_paragraph_text = page.eval_on_selector(
        elms.FIRST_CUSTOM_ELEMENT,
        "element => element.shadowRoot.querySelector('p').textContent"
    )
    assert shadow_paragraph_text == "Let's have some different text!", f"Текст в Shadow DOM некорректен: {shadow_paragraph_text}"

    # 8. Фиксация результата
    allure.attach(
        f"Количество кастомных элементов: {custom_elements_count}\n"
        f"Текст первого элемента: {first_element_text}\n"
        f"Элементы второго элемента: {second_element_list_items}\n"
        f"Текст в Shadow DOM: {shadow_paragraph_text}",
        name="Детали проверки Simple Template",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/simple_template_page.png")
    allure.attach.file(
        "./screenshots/simple_template_page.png",
        name="Simple Template Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )