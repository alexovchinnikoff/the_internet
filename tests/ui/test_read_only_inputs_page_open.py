# tests/ui/test_redirect_link_page_open.py
import allure
from playwright.sync_api import Page
from pages.read_only_inputs_page import ReadOnlyInputsPageElms

@allure.feature("Read-only Inputs")
@allure.story("Работа с полями ввода разного типа")
@allure.title("Тест: Проверка read-only, disabled и переключения состояния")
def test_read_only_inputs(page: Page):
    elms = ReadOnlyInputsPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/read_only_inputs")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка начального состояния
    initial_textfield_value = page.locator(elms.TEXTFIELD).get_attribute("value")
    assert initial_textfield_value == "I am editable", f"Начальное значение textfield некорректно: {initial_textfield_value}"
    assert not page.locator(elms.TEXTFIELD).has_attribute("readonly"), "Textfield изначально имеет атрибут readonly"

    # Поле always-readonly должно быть readonly с самого начала
    assert page.locator(elms.ALWAYS_READONLY).has_attribute("readonly"), "Поле always-readonly не имеет атрибута readonly"
    always_readonly_value = page.locator(elms.ALWAYS_READONLY).get_attribute("value")
    assert always_readonly_value == "You cannot change me", f"Значение always-readonly некорректно: {always_readonly_value}"

    # Отключённое поле должно быть disabled
    assert page.locator(elms.DISABLED_INPUT).is_disabled(), "Поле disabled не отключено"
    disabled_value = page.locator(elms.DISABLED_INPUT).get_attribute("value")
    assert disabled_value == "I am disabled", f"Значение disabled поля некорректно: {disabled_value}"

    # 4. Сценарий: Переключение чекбокса (включение read-only)
    page.click(elms.CHECKBOX)
    page.wait_for_timeout(500)  # Ждём обновления состояния

    # Проверяем, что textfield стал readonly и изменил значение
    assert page.locator(elms.TEXTFIELD).has_attribute("readonly"), "Textfield не получил атрибут readonly после клика по чекбоксу"
    new_textfield_value = page.locator(elms.TEXTFIELD).get_attribute("value")
    assert new_textfield_value == "You cannot change me", f"Значение textfield после переключения некорректно: {new_textfield_value}"

    # 5. Сценарий: Отключение чекбокса (возвращение к редактируемому состоянию)
    page.click(elms.CHECKBOX)  # Снимаем галочку
    page.wait_for_timeout(500)

    assert not page.locator(elms.TEXTFIELD).has_attribute("readonly"), "Textfield всё ещё имеет атрибут readonly после снятия галочки"
    final_textfield_value = page.locator(elms.TEXTFIELD).get_attribute("value")
    assert final_textfield_value == "I am editable", f"Значение textfield после снятия галочки некорректно: {final_textfield_value}"

    # 6. Фиксация результата
    allure.attach(
        f"Начальное состояние:\n"
        f"  textfield: '{initial_textfield_value}', readonly: {page.locator(elms.TEXTFIELD).has_attribute('readonly')}\n"
        f"  always-readonly: '{always_readonly_value}', readonly: {page.locator(elms.ALWAYS_READONLY).has_attribute('readonly')}\n"
        f"  disabled: '{disabled_value}', disabled: {page.locator(elms.DISABLED_INPUT).is_disabled()}\n\n"
        f"После включения read-only:\n"
        f"  textfield: '{new_textfield_value}', readonly: {page.locator(elms.TEXTFIELD).has_attribute('readonly')}\n\n"
        f"После отключения read-only:\n"
        f"  textfield: '{final_textfield_value}', readonly: {page.locator(elms.TEXTFIELD).has_attribute('readonly')}",
        name="Детали проверки Read-only Inputs",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/read_only_inputs_page.png")
    allure.attach.file(
        "./screenshots/read_only_inputs_page.png",
        name="Read-only Inputs Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )