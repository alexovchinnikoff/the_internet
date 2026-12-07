# tests/ui/test_dyna_cont_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_cont_page import DynaContPageElms

@allure.feature("Динамический контент (Dynamic Content)")
@allure.story("Открытие страницы Dynamic Content и проверка изменения контента")
@allure.title("Тест: Открытие страницы Dynamic Content и валидация поведения при обновлении")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу Dynamic Content; "
    "2) корректность URL; "
    "3) видимость заголовка страницы; "
    "4) поведение динамического контента при повторном нажатии кнопки: "
    "   - верхние и средние блоки не меняются; "
    "   - нижний блок обновляется."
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

    with allure.step("4. Проверка URL страницы"):
        assert "/dynamic_content" in page.url, "URL не содержит ожидаемый путь '/dynamic_content'"

    with allure.step("5. Проверка видимости заголовка"):
        assert page_header.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал"

    with allure.step("6. Получение начального состояния контента"):
        # Кликаем первый раз для инициализации контента
        user.click_element(elms.MAKE_STATIC)

        # Получаем текст блоков ДО обновления
        text_up_before = page.locator("//div[@class='large-10 columns']").nth(0).inner_text()
        text_mid_before = page.locator("//div[@class='large-10 columns']").nth(1).inner_text()
        text_low_before = page.locator("//div[@class='large-10 columns']").nth(2).inner_text()

    with allure.step("7. Обновление контента и получение конечного состояния"):
        # Кликаем второй раз для обновления контента
        user.click_element(elms.MAKE_STATIC)

        # Ждём обновления интерфейса
        page.wait_for_timeout(1000)  # Можно заменить на более семантичное ожидание, если есть селектор обновлённого состояния

        # Получаем текст блоков ПОСЛЕ обновления
        text_up_after = page.locator("//div[@class='large-10 columns']").nth(0).inner_text()
        text_mid_after = page.locator("//div[@class='large-10 columns']").nth(1).inner_text()
        text_low_after = page.locator("//div[@class='large-10 columns']").nth(2).inner_text()

    with allure.step("8. Проверка поведения динамического контента"):
        # Верхние и средние блоки должны остаться неизменными
        assert text_up_before == text_up_after, "Верхний блок изменился при повторном нажатии — не соответствует ожидаемому поведению"
        assert text_mid_before == text_mid_after, "Средний блок изменился при повторном нажатии — не соответствует ожидаемому поведению"

        # Нижний блок должен обновиться
        assert text_low_before != text_low_after, "Нижний блок не обновился при повторном нажатии — функционал не работает"

    with allure.step("9. Фиксация результата (скриншот)"):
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
        f"Начальное состояние нижнего блока: '{text_low_before}'\n"
        f"Конечное состояние нижнего блока: '{text_low_after}'\n"
        f"Блоки изменились: верхний — {text_up_before != text_up_after}, "
        f"средний — {text_mid_before != text_mid_after}, "
        f"нижний — {text_low_before != text_low_after}",
        name="Детали проверки динамического контента",
        attachment_type=allure.attachment_type.TEXT
    )