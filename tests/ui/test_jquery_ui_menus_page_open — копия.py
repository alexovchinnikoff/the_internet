# tests/ui/test_jquery_ui_menus_page_open.py
# tests/ui/test_jquery_ui_menus_navigation.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.jquery_ui_menus_page import JqueryUiMenusPageElms, JqueryUiMenusPage

@allure.feature("jQuery UI Menu")
@allure.story("Навигация по выпадающему меню")
@allure.title("Тест: Навигация по пунктам меню jQuery UI")
@allure.description(
    "Проверяет навигацию по пунктам меню: наведение, клик и переход по ссылкам."
)
@allure.severity(allure.severity_level.HIGH)
def test_jquery_ui_menu_navigation(page: Page):
    # Предполагаем, что страница уже открыта — либо через предыдущий тест, либо напрямую
    page.goto(JqueryUiMenusPage.url)
    page.wait_for_load_state("networkidle")

    # --- Шаг 1: Инициализация локаторов ---
    elms = JqueryUiMenusPageElms()
    item_enabled_locator = page.locator(elms.ITEM_ENABLED)
    item_downloads_locator = page.locator(elms.ITEM_DOWNLOADS)
    item_back_to_jquery_locator = page.locator(elms.ITEM_BACK_TO_JQUERY)

    # --- Шаг 2: Сценарий — навигация по меню ---
    with allure.step("1. Сценарий: Наведение на 'Enabled' и клик по 'Downloads'"):
        # Наводим курсор на пункт 'Enabled', чтобы открыть подменю
        item_enabled_locator.hover()
        page.wait_for_timeout(1000)  # Небольшой таймаут для стабильности

        # Клик по пункту 'Downloads'
        item_downloads_locator.click()
        page.wait_for_load_state("networkidle")  # Ждём загрузки после клика

        # Проверяем, что ссылка 'Back to JQuery UI' видна после перехода
        item_back_to_jquery_locator.wait_for(state="visible", timeout=3000)
        assert item_back_to_jquery_locator.is_visible(), \
            "Ссылка 'Back to JQuery UI' должна быть видна после клика по 'Downloads'"

    # --- Шаг 3: Фиксация результата ---
    allure.attach(
        f"Сценарий выполнен: ✅ Наведение на 'Enabled' → клик по 'Downloads'\n"
        f"Ссылка 'Back to JQuery UI': видна после перехода",
        name="Итог проверки навигации jQuery UI Menu",
        attachment_type=allure.attachment_type.TEXT
    )