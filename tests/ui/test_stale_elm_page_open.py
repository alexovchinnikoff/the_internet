# tests/ui/test_stale_elm_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.stale_elm_page import StaleElmPageElms

@allure.feature("Stale Element")
@allure.story("Проверка поведения при перерисовке DOM и работе со stale элементами")
@allure.title("Тест: Перерисовка списка и обработка stale element")
def test_stale_element_behavior(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_STALEELM)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = StaleElmPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/stale_element")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    initial_count = page.text_content(elms.RENDER_COUNT)
    assert initial_count == "Rebuilt 0 times", f"Некорректный начальный счётчик: {initial_count}"
    assert page.locator(elms.TIMER_STATUS).text_content() == "Timer: off", "Статус таймера некорректен"

    # 4. Проверка наличия всех элементов списка
    items = page.locator(elms.ITEMS_LIST).locator(".item")
    assert items.count() == 3, f"Ожидается 3 элемента, найдено: {items.count()}"

    item_1_text = page.text_content(elms.ITEM_1)
    item_2_text = page.text_content(elms.ITEM_2)
    item_3_text = page.text_content(elms.ITEM_3)

    assert item_1_text == "Item 1", f"Текст первого элемента некорректен: {item_1_text}"
    assert item_2_text == "Item 2", f"Текст второго элемента некорректен: {item_2_text}"
    assert item_3_text == "Item 3", f"Текст третьего элемента некорректен: {item_3_text}"

    # 5. Сценарий: Нажатие кнопки перерисовки
    page.click(elms.RERENDER_BUTTON)
    page.wait_for_timeout(1000)  # Ждём перерисовки

    new_count = page.text_content(elms.RENDER_COUNT)
    assert new_count == "Rebuilt 1 time", f"Счётчик не обновился корректно: {new_count}"

    # Проверяем, что элементы обновились (ссылки стали stale)
    with page.expect_error("StaleElementError"):
        # Пытаемся использовать старую ссылку — должно возникнуть исключение
        page.locator(elms.ITEM_1).click()  # Это вызовет StaleElementError

    # 6. Сценарий: Проверка работы с динамическими элементами
    # Получаем актуальные ссылки после перерисовки
    current_item_1 = page.locator(elms.ITEM_BY_INDEX.format(1))
    assert current_item_1.is_visible(), "Первый элемент после перерисовки не виден"

    # 7. Сценарий: Имитация работы с таймером (через URL)
    page.goto("https://the-internet.herokuapp.com/stale_element?interval=2000")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)  # Ждём несколько циклов таймера

    final_count = page.text_content(elms.RENDER_COUNT)
    timer_status = page.text_content(elms.TIMER_STATUS)

    assert "Timer: every 2000 ms" in timer_status, f"Статус таймера некорректен: {timer_status}"
    assert int(final_count.split()[1]) > 1, f"Таймер не сработал: {final_count}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Начальный счётчик: {initial_count}\n"
        f"Счётчик после клика: {new_count}\n"
        f"Финальный счётчик с таймером: {final_count}\n"
        f"Статус таймера: {timer_status}\n"
        f"Элементы списка обновляются корректно",
        name="Детали проверки Stale Element",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/stale_elm_page.png")
    allure.attach.file(
        "./screenshots/stale_elm_page.png",
        name="Stale Element Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )