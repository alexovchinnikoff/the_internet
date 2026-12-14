# tests/ui/test_slow_res_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.slow_res_page import SlowResPageElms


@allure.feature("Slow Resources")
@allure.story("Проверка загрузки страницы с медленным внешним ресурсом")
@allure.title("Тест: Загрузка страницы при наличии медленного запроса")
def test_slow_resources_load(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SLOWREST)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SlowResPageElms()

    # 1. Переход на страницу
    # Важно: устанавливаем разумный таймаут, так как страница содержит медленный запрос.
    # Playwright не должен падать из-за того, что какой-то JS-запрос выполняется долго.
    page.goto("https://the-internet.herokuapp.com/slow_resources", timeout=60000)

    # Ждем полной загрузки основного контента (не ждем завершения медленного запроса)
    page.wait_for_load_state("domcontentloaded")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка наличия основного блока контента
    assert page.locator(elms.EXAMPLE_BLOCK).is_visible(), "Блок примера не найден"

    # 4. Проверка вспомогательных элементов
    assert page.locator(elms.SKIP_LINK).is_visible(), "Ссылка 'Skip to content' не видна"
    assert page.locator(elms.HOME_LINK).is_visible(), "Домашняя ссылка не видна"
    assert page.locator(elms.PAGE_FOOTER).is_visible(), "Подвал страницы не виден"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 5. Фиксация результата
    allure.attach(
        f"Страница успешно загружена.\n"
        f"Заголовок: {page.text_content(elms.PAGE_HEADER)}\n"
        f"Статус загрузки: domcontentloaded",
        name="Детали проверки Slow Resources",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/slow_res_page.png")
    allure.attach.file(
        "./screenshots/slow_res_page.png",
        name="Slow Resources Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )