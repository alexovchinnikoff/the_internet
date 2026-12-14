# tests/ui/test_adv_shadDOM_form_submit.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_shad_DOM_page import AdvShadDOMPageElms


@allure.feature("Работа с формой в Shadow DOM")
@allure.story("Заполнение формы и проверка результата")
@allure.title("Тест: Отправка формы на странице Advanced Shadow DOM")
@allure.description("Проверяет заполнение формы, выбор рейтинга, отправку и валидацию результата.")
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_shadDOM_form_submit(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = AdvShadDOMPageElms()


    with allure.step("2. Инициализация локаторов"):
        header_locator = page.locator(elms.HEADER)
        card_button_locator = page.locator(elms.CARD_BUTTON)
        field_name_locator = page.locator(elms.FIELD_NAME)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        form_result_locator = page.locator(elms.FORM_RESULT)
        star_1_locator = page.locator(elms.STAR_1)

    with allure.step("3. Проверка начального состояния элементов"):
        # Ждём видимости ключевых элементов
        try:
            field_name_locator.wait_for(state="visible", timeout=5000)
            submit_button_locator.wait_for(state="visible", timeout=5000)
            form_result_locator.wait_for(state="visible", timeout=5000)
        except Exception as e:
            page.screenshot(path="./screenshots/debug_form_elements_missing.png")
            assert False, f"Ключевые элементы формы не появились: {e}"

        # Проверяем видимость
        assert header_locator.is_visible(), "Заголовок не виден"
        assert card_button_locator.is_visible(), "Кнопка 'Click me' не видна"
        assert field_name_locator.is_visible(), "Поле имени не видно"
        assert submit_button_locator.is_visible(), "Кнопка Submit не видна"
        assert form_result_locator.is_visible(), "Блок результата не виден"

        # Убеждаемся, что блок результата изначально пуст
        initial_result = form_result_locator.inner_text()
        assert "Submitted name" not in initial_result, "Результат формы не должен содержать данные до отправки"

    with allure.step("4. Заполнение формы и выбор рейтинга"):
        field_name_locator.fill("Test User")
        star_1_locator.click()
        page.wait_for_timeout(1000)  # Ждём обновления состояния компонента

    with allure.step("5. Отправка формы"):
        submit_button_locator.click()
        page.wait_for_timeout(2000)  # Ждём рендеринг результата

    with allure.step("6. Проверка результата формы"):
        try:
            form_result_locator.wait_for(state="visible", timeout=5000)
        except Exception:
            page.screenshot(path="./screenshots/debug_form_result_missing.png")
            assert False, "Блок результата формы так и не появился после отправки"

        result_text = form_result_locator.inner_text()
        assert "Submitted name: Test User" in result_text, f"Ожидался успех, но получен: {result_text}"
        assert "rating: 1" in result_text, "В результате должно быть указано количество звёзд"

    with allure.step("7. Фиксация результата"):
        screenshot_path = "./screenshots/adv_shadDOM_form_submit_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="adv_shadDOM_form_submit_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Результат формы: {result_text}\n"
            f"Статус: УСПЕХ",
            name="Детали проверки формы",
            attachment_type=allure.attachment_type.TEXT
        )