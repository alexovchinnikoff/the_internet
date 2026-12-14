# tests/ui/test_slow_fail_api_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.slow_fail_api_page import SlowFailApiPageElms

@allure.feature("Slow & Failing API")
@allure.story("Проверка поведения при вызове медленного и нестабильного API")
@allure.title("Тест: Вызов API с задержками и обработкой ошибок")
def test_slow_api_page_open(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SLOWFAIL)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SlowFailApiPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/slow_api")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    initial_status = page.text_content(elms.STATUS_TEXT)
    assert initial_status == "Not called yet", f"Некорректный начальный статус: {initial_status}"
    assert page.locator(elms.ATTEMPTS_LIST).text_content() == "", "Список попыток не пуст"

    # 4. Сценарий: Настройка параметров API (задержка 1000 мс, 2 ошибки, статус 500)
    page.fill(elms.DELAY_INPUT, "1000")
    page.fill(elms.FAIL_INPUT, "2")
    page.select_option(elms.STATUS_SELECT, "500")

    # Убеждаемся, что чекбокс Retry активен (по умолчанию он checked)
    assert page.locator(elms.RETRY_CHECKBOX).is_checked(), "Чекбокс Retry не активен"

    # 5. Вызов API
    page.click(elms.CALL_API_BUTTON)

    # Ожидаем изменения статуса на "Loading..."
    page.wait_for_selector(elms.STATUS_TEXT, state="visible")
    loading_status = page.text_content(elms.STATUS_TEXT)
    assert "Loading" in loading_status, f"Статус не обновился на Loading: {loading_status}"

    # Ждем завершения всех попыток (максимум 3 попытки + базовая задержка)
    # В реальном тесте здесь можно использовать более точные ожидания, например,
    # ожидание появления элементов в списке попыток
    page.wait_for_timeout(5000)

    # 6. Проверка финального статуса
    final_status = page.text_content(elms.STATUS_TEXT)
    assert "Gave up" in final_status or "message" in final_status, f"Некорректный финальный статус: {final_status}"

    # 7. Проверка списка попыток
    attempts_count = page.locator(elms.ATTEMPTS_LIST).locator("li").count()
    # Ожидаем минимум 1 попытку, максимум 3 (если сработал retry)
    assert attempts_count >= 1, f"Список попыток пуст: {attempts_count}"
    assert attempts_count <= 3, f"Слишком много попыток: {attempts_count}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Начальный статус: {initial_status}\n"
        f"Параметры API: Delay=1000, Fail=2, Status=500\n"
        f"Статус во время загрузки: {loading_status}\n"
        f"Финальный статус: {final_status}\n"
        f"Количество попыток: {attempts_count}",
        name="Детали проверки Slow API",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/slow_fail_api_page.png")
    allure.attach.file(
        "./screenshots/slow_fail_api_page.png",
        name="Slow & Failing API Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )