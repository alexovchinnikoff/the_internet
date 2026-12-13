# tests/ui/test_redirect_link_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.read_only_inputs_page import ReadOnlyInputsPageElms

@allure.feature("Read-only Inputs")
@allure.story("Работа с полями ввода разного типа")
@allure.title("Тест: Проверка read-only, disabled и переключения состояния")
def test_read_only_inputs(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_READONIN)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ReadOnlyInputsPageElms()

    # 2. Проверка заголовка
    assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"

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

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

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