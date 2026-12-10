# tests/ui/test_drag_drop_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.drag_drop_page import DragNDropPageElms


@allure.feature("Функционал Drag and Drop")
@allure.story("Проверка открытия страницы Drag and Drop")
@allure.title("Тест: Открытие страницы Drag and Drop и валидация элементов")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу Drag and Drop; "
    "2) корректность URL; "
    "3) видимость заголовка страницы; "
    "4) наличие и видимость объектов для перетаскивания (A и B); "
    "5) общее количество объектов на странице."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_drag_drop_page_open(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_DROPDOWN)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = DragNDropPageElms()
        page_header = page.locator(elms.HEADER)
        obj_a = page.locator(elms.OBJECT_LEFT)
        obj_b = page.locator(elms.OBJECT_RIGHT)
        objs = page.locator(elms.OBJECTS)

    with allure.step("4. Проверка URL страницы"):
        assert "/drag_and_drop" in page.url, "URL не содержит ожидаемый путь '/drag_and_drop'"

    with allure.step("5. Проверка видимости ключевых элементов"):
        assert page_header.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал"
        assert obj_a.is_visible(), "Объект слева (квадрат A) не виден — функционал перетаскивания недоступен"
        assert obj_b.is_visible(), "Объект справа (квадрат B) не виден — функционал перетаскивания недоступен"
        assert objs.count() == 2, f"Количество объектов не соответствует ожидаемому. Ожидалось 2, найдено: {objs.count()}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    with allure.step("6. Фиксация результата (скриншот)"):
        # Относительный путь обеспечивает переносимость теста (работает в CI/CD, на разных машинах)
        screenshot_path = "./screenshots/open_drag_drop_page_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="open_drag_drop_page_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Добавляем текстовую информацию в отчёт Allure для удобства анализа
    allure.attach(
        f"URL: {page.url}\n"
        f"Заголовок: {page_header.inner_text()}\n"
        f"Количество объектов: {objs.count()}",
        name="Детали страницы",
        attachment_type=allure.attachment_type.TEXT
    )