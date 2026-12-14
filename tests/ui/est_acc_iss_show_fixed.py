# tests/ui/test_acc_iss_show_fixed.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.acc_iss_page import AccIssPageElms


@allure.feature("Навигация и переходы")
@allure.story("Проверка перехода на страницу FIXED Accessibility Issues")
@allure.title("Тест: Открытие страницы FIXED Accessibility Issues и валидация контента")
@allure.description(
    "Проверяет, что пользователь может перейти на страницу FIXED Accessibility Issues, "
    "страница загружается корректно, и на ней присутствует ожидаемый контент."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_acc_iss_show_fixed(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу Accessibility Issues"):
        user.click_element(MainPageElms.LINK_ACCISS)
        user.wait_sec(1)

    with allure.step("3. Переход по ссылке к FIXED версии страницы"):
        user.click_element(AccIssPageElms.HREF)
        user.wait_sec(1)

    with allure.step("4. Локализация элементов на странице FIXED Accessibility Issues"):
        elms = AccIssPageElms()
        header_locator = page.locator(elms.HEADER)
        text_locator = page.locator(elms.DESCRIPTION_FIXED)
        fp_link_locator = page.locator(elms.HREF_FIXED)
        table_locator = page.locator(elms.TABLE)
        img_locator = page.locator(elms.IMAGE_FIXED)
        text_input_locator = page.locator(elms.TEXT_INPUT_LABEL)
        droplist_locator = page.locator(elms.DROPLIST)
        droplist_label_locator = page.locator(elms.DROPLIST_LABEL)
        button_locator = page.locator(elms.BUTTON_FIXED)
        button_icon_locator = page.locator(elms.BUTTON_ICON_FIXED)
        icon_link_locator = page.locator(elms.ICON_LINK_FIXED)
        icon_icon_locator = page.locator(elms.ICON_ICON_FIXED)
        faint_text_locator = page.locator(elms.FAINT_TEXT_FIXED)
        bad_role_locator = page.locator(elms.BAD_ROLE_FIXED)
        skip_head_locator = page.locator(elms.SKIP_HEAD_FIXED)

    with allure.step("5. Проверка базовой структуры страницы"):
        assert header_locator.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал."
        assert text_locator.is_visible(), "Основной текст отсутствует — страница выглядит пустой."

    with allure.step("6. Проверка интерактивных элементов"):
        assert table_locator.is_visible(), "Таблица с проблемами доступности не отображается — пользователь не видит список дефектов."
        assert text_input_locator.is_visible(), "Поле ввода не видно — невозможно оставить комментарий."
        assert droplist_locator.is_visible(), "Выпадающий список не отображается — нельзя применить фильтр."
        assert button_locator.is_visible(), "Кнопка не видна — действие нельзя выполнить."
        assert fp_link_locator.is_visible(), "Ссылка не видна — действие нельзя выполнить."

    with allure.step("7. Проверка элементов доступности"):
        assert faint_text_locator.is_visible(), "Текст с низкой контрастностью (easy-read) не виден — нарушены требования WCAG для слабовидящих."
        assert bad_role_locator.is_visible(), "Элемент с некорректной ARIA‑ролью отсутствует — скринридеры не смогут корректно озвучить интерфейс."
        assert skip_head_locator.is_visible(), "Skip‑link (переход к контенту) не отображается — нарушена навигация для пользователей с клавиатурой и скринридерами."

    with allure.step("8. Проверка визуальных элементов"):
        assert img_locator.is_visible(), "Иллюстрация не загрузилась — нарушена визуальная подача информации."
        assert icon_link_locator.is_visible(), "Иконка‑ссылка не видна — часть навигации недоступна."
        assert button_icon_locator.is_visible(), "Иконка кнопки не видна."
        assert icon_icon_locator.is_visible(), "Иконка в иконке не видна."

    with allure.step("9. Валидация URL и контента"):
        assert "/accessibility_issues?fixed=true" in page.url, "Неверный URL: страница не перешла на /accessibility_issues"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

        assert header_text, "Заголовок страницы пустой"
        assert text_text, "Текст страницы пустой"

    with allure.step("10. Фиксация результата (Скриншот)"):
        screenshot_path = "./screenshots/fixed_acc_iss_page_screenshot.png"  # Относительный путь
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="fixed_acc_iss_page_screenshot",
                           attachment_type=allure.attachment_type.PNG)

        allure.attach(
            f"URL: {page.url}\nHeader: {header_text}\nText: {text_text}",
            name="Детали страницы",
            attachment_type=allure.attachment_type.TEXT
        )
