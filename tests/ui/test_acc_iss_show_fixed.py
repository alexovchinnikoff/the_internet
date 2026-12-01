# tests/ui/test_acc_iss_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.acc_iss_page import AccIssPageElms


@allure.feature("Навигация и переходы")
@allure.story("Проверка перехода на страницу Accessibility Issues")
@allure.title("Тест: Открытие страницы Accessibility Issues и валидация контента")
@allure.description("Проверяет, что пользователь может перейти на страницу Accessibility Issues, страница загружается корректно, и на ней присутствует ожидаемый контент.")
@allure.severity(allure.severity_level.CRITICAL)
def test_acc_iss_page_open(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)

    with allure.step("2. Переход на страницу Accessibility Issues"):
        user.click_element(MainPageElms.LINK_ACCISS)
        # Небольшая пауза после клика, чтобы страница успела начать загрузку
        user.wait_sec(1)

    with allure.step("3. Клик по ссылке"):
        user.click_element(AccIssPageElms.SHOW_FIXED)
        # Небольшая пауза после клика, чтобы страница успела начать загрузку
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице Accessibility Issues"):
        elms = AccIssPageElms()
        header_locator = page.locator(elms.PAGE_HEADER)
        text_locator = page.locator(elms.PAGE_TEXT_FIXED)
        fp_link_locator = page.locator(elms.SHOW_FIXED_FIXED)
        table_locator = page.locator(elms.TABLE)
        img_locator = page.locator(elms.PAGE_IMAGE_FIXED)
        text_input_locator = page.locator(elms.TEXT_INPUT_LABEL)
        droplist_locator = page.locator(elms.DROPLIST_LABEL)
        button_locator = page.locator(elms.BUTTON_FIXED)
        button_icon_locator = page.locator(elms.BUTTON_ICON_FIXED)
        icon_link_locator = page.locator(elms.ICON_LINK_FIXED)
        icon_icon_locator = page.locator(elms.ICON_ICON_FIXED)
        faint_text_locator = page.locator(elms.FAINT_TEXT_FIXED)
        bad_role_locator = page.locator(elms.BAD_ROLE_FIXED)
        skip_head_locator = page.locator(elms.SKIP_HEAD_FIXED)

        # Явные проверки видимости (лучше, чем просто wait_sec)
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert text_locator.is_visible(), "Текст на странице не виден"
        assert table_locator.is_visible(), "Таблица на странице не виден"
        assert img_locator.is_visible(), "Картинка на странице не виден"
        assert text_input_locator.is_visible(), "поле ввода на странице не виден"
        assert fp_link_locator.is_visible(), "Ссылка на странице не виден"
        assert droplist_locator.is_visible(), "Выпадающий список на странице не виден"
        assert button_locator.is_visible(), "Кнопка на странице не виден"
        assert button_icon_locator.is_visible(), "Иконка кнопки на странице не виден"
        assert icon_link_locator.is_visible(), "Иконка на странице не виден"
        assert icon_icon_locator.is_visible(), "Иконка в иконке на странице не виден"
        assert faint_text_locator.is_visible(), "Неконтрастный текст на странице"
        assert bad_role_locator.is_visible(), "Роль некорректна"
        assert skip_head_locator.is_visible(), "Пропущенный заголовок"
        
    with allure.step("4. Валидация URL и контента"):
        assert "/accessibility_issues?fixed=true" in page.url, "Неверный URL: страница не перешла на /accessibility_issues"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

        assert header_text, "Заголовок страницы пустой"
        assert text_text, "Текст страницы пустой"

    with allure.step("5. Фиксация результата (Скриншот)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/fixed_acc_iss_page_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="fixed_acc_iss_page_screenshot",
                           attachment_type=allure.attachment_type.PNG)

        # Вывод данных в отчет Allure (вместо print)
        allure.attach(
            f"URL: {page.url}\nHeader: {header_text}\nText: {text_text}",
            name="Детали страницы",
            attachment_type=allure.attachment_type.TEXT
        )