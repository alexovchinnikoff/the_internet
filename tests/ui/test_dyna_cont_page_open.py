# tests/ui/test_dyna_cont_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_cont_page import DynaContPageElms

@allure.feature("Динамический контент (Dynamic Content)")
@allure.story("Открытие страницы Dynamic Content и базовая валидация элементов")
@allure.title("Тест: Открытие страницы Dynamic Content и проверка наличия элементов")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу Dynamic Content; "
    "2) корректность URL; "
    "3) видимость заголовка, текста и изображений; "
    "4) наличие и видимость кнопки 'Make it static'; "
    "5) соответствие количества изображений и подписей ожидаемым значениям."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dyna_cont_page_open(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы и подготовка к переходу"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")
        page.wait_for_selector(MainPageElms.LINK_DYNACONT)

    with allure.step("2. Переход на страницу Dynamic Content"):
        user.click_element(MainPageElms.LINK_DYNACONT)
        page.wait_for_load_state("networkidle")
        page.wait_for_selector(DynaContPageElms.PAGE_HEADER)

    with allure.step("3. Локализация элементов страницы"):
        elms = DynaContPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        page_text = page.locator(elms.PAGE_TEXT)
        page_images = page.locator(elms.PAGE_IMAGES)
        text = page.locator(elms.TEXT)
        make_static = page.locator(elms.MAKE_STATIC)

    with allure.step("4. Проверка URL страницы"):
        assert "/dynamic_content" in page.url, "URL не содержит ожидаемый путь '/dynamic_content'"

    with allure.step("5. Проверка видимости ключевых элементов"):
        assert page_header.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал"
        assert page_text.is_visible(), "Основной текст страницы не виден — контент не отображается"
        assert make_static.is_visible(), "Кнопка 'Make it static' не видна — функционал обновления недоступен"

    with allure.step("6. Проверка количества изображений и подписей"):
        assert page_images.count() == 3, f"Количество изображений не соответствует ожидаемому. Ожидалось 3, найдено: {page_images.count()}"
        assert text.count() == 3, f"Количество подписей не соответствует ожидаемому. Ожидалось 3, найдено: {text.count()}"

    with allure.step("7. Фиксация результата (скриншот)"):
        # Используем относительный путь для переносимости теста
        screenshot_path = "./screenshots/dyna_cont_page_open_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="dyna_cont_page_open_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Добавляем детали страницы в отчёт Allure для удобства анализа
    allure.attach(
        f"URL: {page.url}\n"
        f"Заголовок: {page_header.inner_text()}\n"
        f"Количество изображений: {page_images.count()}\n"
        f"Количество подписей: {text.count()}",
        name="Детали страницы",
        attachment_type=allure.attachment_type.TEXT
    )