# tests/ui/test_dyna_cont_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_ctrls_page import DynaCtrlsPageElms, DynaCtrlsPage


@allure.feature("Dynamic Controls")
@allure.story("Проверка динамического добавления/удаления и включения/выключения элементов")
@allure.title("Тест: Dynamic Controls (Remove/Add & Enable/Disable)")
def test_dynamic_controls_full_flow(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_DYNACTRLS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = DynaCtrlsPageElms()

    # 1. Переход на страницу
    page.goto(DynaCtrlsPage.url)
    page.wait_for_load_state("networkidle")

    # --- ЧАСТЬ 1: Remove / Add (Чекбокс) ---
    with allure.step("Проверка секции Remove/Add"):
        assert page.locator(elms.SECTION_REMOVE_ADD).is_visible(), "Секция Remove/Add не найдена"

        # Изначально чекбокс есть, кнопка 'Remove'
        assert page.locator(elms.CHECKBOX_ELEMENT).is_visible(), "Чекбокс не виден изначально"
        assert page.locator(elms.BTN_CHECKBOX_ACTION).inner_text() == "Remove", "Кнопка должна быть 'Remove'"

        # Клик по кнопке
        page.locator(elms.BTN_CHECKBOX_ACTION).click()

        # Ждем появления индикатора загрузки (JS работает 3 сек)
        page.locator(elms.LOADING_INDICATOR).wait_for(state="visible", timeout=4000)

        # Ждем исчезновения индикатора и появления сообщения
        page.locator(elms.LOADING_INDICATOR).wait_for(state="hidden", timeout=4000)
        page.locator(elms.MSG_CHECKBOX_RESULT).wait_for(state="visible", timeout=2000)

        assert "It's gone!" in page.locator(elms.MSG_CHECKBOX_RESULT).inner_text(), "Неверное сообщение после удаления"
        assert not page.locator(elms.CHECKBOX_ELEMENT).is_visible(), "Чекбокс должен исчезнуть"

        # Повторный клик (теперь кнопка должна стать 'Add')
        # Примечание: текст кнопки обновился, но локатор тот же
        page.locator(elms.BTN_CHECKBOX_ACTION).click()

        page.locator(elms.LOADING_INDICATOR).wait_for(state="visible", timeout=4000)
        page.locator(elms.LOADING_INDICATOR).wait_for(state="hidden", timeout=4000)

        assert "It's back!" in page.locator(
            elms.MSG_CHECKBOX_RESULT).inner_text(), "Неверное сообщение после добавления"
        assert page.locator(elms.CHECKBOX_ELEMENT).is_visible(), "Чекбокс должен вернуться"

    # --- ЧАСТЬ 2: Enable / Disable (Инпут) ---
    with allure.step("Проверка секции Enable/Disable"):
        assert page.locator(elms.SECTION_ENABLE_DISABLE).is_visible(), "Секция Enable/Disable не найдена"

        # Изначально поле отключено, кнопка 'Enable'
        input_field = page.locator(elms.INPUT_FIELD)
        assert input_field.is_visible(), "Поле ввода не видно"
        assert input_field.is_enabled() is False, "Поле должно быть disabled изначально"
        assert page.locator(elms.BTN_INPUT_ACTION).inner_text() == "Enable", "Кнопка должна быть 'Enable'"

        # Клик по кнопке
        page.locator(elms.BTN_INPUT_ACTION).click()

        page.locator(elms.LOADING_INDICATOR).wait_for(state="visible", timeout=4000)
        page.locator(elms.LOADING_INDICATOR).wait_for(state="hidden", timeout=4000)

        assert "It's enabled!" in page.locator(elms.MSG_INPUT_RESULT).inner_text(), "Неверное сообщение после включения"
        assert input_field.is_enabled(), "Поле должно стать enabled"

        # Клик для отключения
        page.locator(elms.BTN_INPUT_ACTION).click()

        page.locator(elms.LOADING_INDICATOR).wait_for(state="visible", timeout=4000)
        page.locator(elms.LOADING_INDICATOR).wait_for(state="hidden", timeout=4000)

        assert "It's disabled!" in page.locator(
            elms.MSG_INPUT_RESULT).inner_text(), "Неверное сообщение после отключения"
        assert input_field.is_enabled() is False, "Поле должно снова стать disabled"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # --- Фиксация результата ---
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ\n"
        f"Все динамические элементы корректно обработаны.",
        name="Детали проверки Dynamic Controls",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/dyna_ctrls_page.png")
    allure.attach.file(
        "./screenshots/dyna_ctrls_page.png",
        name="Dynamic Controls Screenshot",
        attachment_type=allure.attachment_type.PNG
    )