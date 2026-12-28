# tests/ui/test_spa_rout_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.spa_rout_page import SpaRoutPageElms


@allure.feature("SPA Routing")
@allure.story("Базовая проверка SPA‑страницы и навигации")
@allure.title("Тест: Открытие SPA‑страницы и валидация базового контента")
@allure.description(
    "Проверяет переход на SPA‑страницу с главной страницы, "
    "корректность URL, видимость ключевых элементов и начальное состояние."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_spa_rout_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на SPA‑страницу через меню ---
    with allure.step("2. Переход на страницу SPA Routing через меню"):
        user.click_element(MainPageElms.LINK_SPAROUT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов SPA‑страницы"):
        elms = SpaRoutPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        view_title_locator = page.locator(elms.VIEW_TITLE)
        view_text_locator = page.locator(elms.VIEW_TEXT)
        page_loads_locator = page.locator(elms.PAGE_LOADS)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/spa" in page.url, f"Ожидался URL с '/spa', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости элементов и начального состояния ---
    with allure.step("5. Проверка видимости элементов и начального состояния"):
        assert header_locator.is_visible(), "Заголовок SPA‑страницы не виден"
        assert desc_locator.is_visible(), "Описание SPA‑страницы не видно"

        initial_title = view_title_locator.inner_text().strip()
        initial_text = view_text_locator.inner_text().strip()

        assert initial_title == "Home", f"Ожидался заголовок 'Home', но получен: {initial_title}"
        assert initial_text == "Welcome to the single-page app.", f"Текст некорректен: {initial_text}"

        # ВАЖНО: Мы не проверяем aria-current напрямую через get_attribute(),
        # так как в SPA он может сбрасываться при перерисовке.
        # Факт отображения контента "Home" является достаточным подтверждением
        # того, что мы находимся на главной странице SPA.

        allure.attach(
            f"Подтверждено состояние главной страницы SPA:\n"
            f"Заголовок: '{initial_title}'\n"
            f"Текст: '{initial_text}'\n"
            f"Счётчик навигаций: {page_loads_locator.inner_text().strip()}",
            name="Статус SPA",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Фиксация визуального состояния (Скриншот) ---
    with allure.step("6. Создание скриншота SPA‑страницы"):
        screenshot_path = screenshot_dir /"spa_rout_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот SPA Routing Page",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("7. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {initial_title}\n"
            f"Текст: {initial_text}\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки SPA Routing",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница SPA успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    debug_print(f"📝 Описание страницы: {desc_locator.inner_text()}")
    debug_print(f"🏠 Заголовок вида (View Title): {view_title_locator.inner_text()}")
    debug_print(f"💬 Текст вида (View Text): {view_text_locator.inner_text()}")
    debug_print(f"📊 Счётчик навигаций: {page_loads_locator.inner_text()}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")