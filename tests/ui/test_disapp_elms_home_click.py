# tests/ui/test_disapp_elms_home_click.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms

@allure.feature("Навигация по сайту")
@allure.story("Переход на страницу DisApp Elms и возврат на главную")
@allure.title("Тест: Переход на DisApp Elms → клик по ссылке Home → проверка возврата на главную страницу")
@allure.description(
    "Тест проверяет: "
    "1) открытие главной страницы; "
    "2) переход на страницу DisApp Elms по ссылке; "
    "3) клик по ссылке 'Home' на странице DisApp Elms; "
    "4) проверку, что пользователь вернулся на главную страницу (по URL)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_disapp_elms_home_click(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")  # Ждём завершения сетевых запросов
        page.wait_for_selector(MainPageElms.LINK_DISAPPELMS)  # Ждём появления ссылки для перехода

    with allure.step("2. Переход на страницу DisApp Elms"):
        user.click_element(MainPageElms.LINK_DISAPPELMS)
        page.wait_for_load_state("networkidle")  # Ждём загрузки новой страницы
        page.wait_for_selector(DisAppElmsPageElms.HREF_HOME)  # Ждём появления ссылки 'Home'

    with allure.step("3. Клик по ссылке 'Home' на странице DisApp Elms"):
        elms = DisAppElmsPageElms()
        user.click_element(elms.HREF_HOME)
        page.wait_for_load_state("networkidle")  # Ждём возврата на главную страницу

    with allure.step("4. Проверка, что пользователь оказался на главной странице"):
        assert page.url == 'https://the-internet.herokuapp.com/', "URL не соответствует главной странице — пользователь не вернулся корректно"

    with allure.step("5. Фиксация результата (скриншот)"):
        screenshot_path = "./screenshots/disapp_elms_home_click.png"  # Относительный путь — тест будет работать в CI/CD
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="disapp_elms_home_click_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Дополнительная информация для отчёта
    allure.attach(
        f"Текущий URL: {page.url}",
        name="Финальный URL",
        attachment_type=allure.attachment_type.TEXT
    )