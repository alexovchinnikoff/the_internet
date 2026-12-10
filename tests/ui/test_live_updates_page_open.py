# tests/ui/test_large_deep_dom_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.live_updates_page import LiveUpdatesPageElms

@allure.feature("Live Updates")
@allure.story("Работа с серверными событиями (Server-Sent Events)")
@allure.title("Тест: Запуск, получение и завершение обновлений")
def test_live_updates_flow(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_LIVEUPDATE)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = LiveUpdatesPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/live_updates")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    assert page.locator(elms.NOT_CONNECTED_STATUS).is_visible(), "Статус 'Not connected' не отображается"
    assert not page.locator(elms.START_BUTTON).is_disabled(), "Кнопка 'Start' должна быть активна"

    # 4. Запуск обновлений
    page.click(elms.START_BUTTON)

    # 5. Ожидание перехода в статус 'Connecting...'
    page.wait_for_selector(elms.CONNECTING_STATUS)

    # 6. Ожидание подключения (статус 'Connected')
    page.wait_for_selector(elms.CONNECTED_STATUS)

    # 7. Ожидание первого обновления (проверяем, что список не пуст)
    page.wait_for_selector(elms.ALL_UPDATE_ITEMS, state="visible")
    initial_update_count = page.locator(elms.ALL_UPDATE_ITEMS).count()
    assert initial_update_count > 0, "Не получено ни одного обновления"

    # 8. Ожидание завершения (статус 'Done')
    page.wait_for_selector(elms.DONE_STATUS)

    # 9. Проверка, что кнопка снова активна
    assert not page.locator(elms.START_BUTTON).is_disabled(), "Кнопка 'Start' должна стать активной после завершения"

    # 10. Проверка количества обновлений
    final_update_count = page.locator(elms.ALL_UPDATE_ITEMS).count()
    assert final_update_count >= 1, f"Не получено ни одного обновления. Всего: {final_update_count}"

    # 11. Проверка последнего обновления
    last_update_text = page.text_content(elms.LAST_UPDATE_ITEM)
    assert last_update_text != "", "Текст последнего обновления пустой"
    allure.attach(
        f"Количество обновлений: {final_update_count}\n"
        f"Текст последнего обновления: {last_update_text}",
        name="Детали проверки Live Updates",
        attachment_type=allure.attachment_type.TEXT
    )

    # 12. Фиксация результата
    page.screenshot(path="./screenshots/live_updates_page.png")
    allure.attach.file(
        "./screenshots/live_updates_page.png",
        name="Live Updates Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )