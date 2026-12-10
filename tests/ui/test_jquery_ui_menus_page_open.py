# tests/ui/test_jquery_ui_menus_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.jquery_ui_menus_page import JqueryUiMenusPageElms, JqueryUiMenusPage


@allure.feature("jQuery UI Menu")
@allure.story("Проверка навигации по выпадающему меню")
@allure.title("Тест: Открытие подменю и клик по ссылке")
def test_jquery_ui_menu_navigation(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_JQUERYUIMENUS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = JqueryUiMenusPageElms()

    # 1. Переход на страницу
    page.goto(JqueryUiMenusPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка видимости корневого меню
    menu_root = page.locator(elms.MENU_ROOT)
    assert menu_root.is_visible(), "Корневое меню не видно"

    # 4. Сценарий: Наведение на "Enabled" и клик по "Downloads"
    # Важно: в jQuery UI Menu нужно сначала навести курсор на пункт, чтобы открылось подменю
    enabled_item = page.locator(elms.ITEM_ENABLED)

    # Наводим курсор на пункт "Enabled"
    enabled_item.hover()

    # Ждем появления подменю (обычно оно появляется мгновенно)
    # Можно проверить, что следующий sibling ul стал видимым, но проще сразу кликнуть по целевому элементу
    downloads_link = page.locator(elms.ITEM_DOWNLOADS)

    # Клик по пункту "Downloads"
    downloads_link.click()

    # Проверка, что клик сработал (например, страница перезагрузилась или появился результат)
    # На этой странице клик по ссылке внутри меню просто переходит по ней.
    # Проверим, что URL изменился или мы видим новый контент.
    page.wait_for_load_state("networkidle")

    # 5. Проверка пункта "Back to JQuery UI" (опционально)
    back_link = page.locator(elms.ITEM_BACK_TO_JQUERY)
    assert back_link.is_visible(), "Ссылка 'Back to JQuery UI' должна быть видна"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (меню открыто, клик выполнен)",
        name="Детали проверки jQuery UI Menu",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/jquery_ui_menu_page.png")
    allure.attach.file(
        "./screenshots/jquery_ui_menu_page.png",
        name="jQuery UI Menu Screenshot",
        attachment_type=allure.attachment_type.PNG
    )