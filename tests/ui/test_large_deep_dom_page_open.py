# tests/ui/test_large_deep_dom_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.large_deep_dom_page import LargeDeepDomPageElms, LargeDeepDomPage

@allure.feature("Large & Deep DOM")
@allure.story("Базовая проверка страницы с большим и глубоко вложенным DOM")
@allure.title("Тест: Открытие страницы Large & Deep DOM и валидация контента")
@allure.description(
    "Проверяет переход на страницу с большой и глубоко вложенной структурой DOM, "
    "корректность URL, видимость заголовка, описания и ключевых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_large_deep_dom_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Large & Deep DOM через меню ---
    with allure.step("2. Переход на страницу Large & Deep DOM через меню"):
        user.click_element(MainPageElms.LINK_LARGEDEEPDOM)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = LargeDeepDomPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        no_siblings_locator = page.locator(elms.NO_SIBLINGS_TARGET)
        sibling_1_1_locator = page.locator(elms.SIBLING_1_1)
        large_table_locator = page.locator(elms.LARGE_TABLE)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/large" in page.url, f"Ожидался URL с '/large', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Large & Deep DOM' не виден"

        desc_locator.wait_for(state="visible", timeout=5000)
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка глубоко вложенного элемента ---
    with allure.step("6. Проверка глубоко вложенного элемента (No Siblings)"):
        # Даже в глубокой вложенности Playwright находит элемент по ID напрямую
        no_siblings_locator.wait_for(state="visible", timeout=5000)
        assert no_siblings_locator.is_visible(), "Целевой элемент в глубокой вложенности не найден"
        assert "No siblings" in no_siblings_locator.inner_text(), \
            "Неверный текст в целевом элементе"

    # --- Шаг 7: Проверка sibling-элементов ---
    with allure.step("7. Проверка sibling-элементов"):
        sibling_1_1_locator.wait_for(state="visible", timeout=3000)
        assert sibling_1_1_locator.is_visible(), "Элемент sibling-1.1 не найден"
        assert "1.1" in sibling_1_1_locator.inner_text(), "Неверный текст в sibling-1.1"

    # --- Шаг 8: Проверка большой таблицы ---
    with allure.step("8. Проверка большой таблицы"):
        large_table_locator.wait_for(state="visible", timeout=5000)
        assert large_table_locator.is_visible(), "Большая таблица не видна"

    # --- Шаг 9: Проверка вспомогательных элементов ---
    with allure.step("9. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.count() == 1, "Домашняя ссылка отсутствует в DOM"
        assert home_link_locator.is_visible() == False, "Домашняя ссылка видна, а не должна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 10: Фиксация визуального состояния (Скриншот) ---
    with allure.step("10. Создание скриншота страницы"):
        screenshot_path = "./screenshots/large_deep_dom_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Large & Deep DOM",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("11. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Глубоко вложенный элемент: найден ('No siblings')\n"
            f"Sibling-элемент: найден ('1.1')\n"
            f"Большая таблица: видна\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Large & Deep DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Large & Deep DOM успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"🌳 Глубоко вложенный элемент: найден ('No siblings')")
    debug_print(f"👥 Sibling-элемент: найден ('1.1')")
    debug_print(f"📊 Большая таблица: видна")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")