# tests/ui/test_slow_res_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.slow_res_page import SlowResPageElms

@allure.feature("Slow Resources")
@allure.story("Базовая проверка страницы с медленным внешним ресурсом")
@allure.title("Тест: Открытие страницы с медленным запросом и валидация контента")
@allure.description(
    "Проверяет переход на страницу Slow Resources с главной страницы, "
    "корректность URL, видимость ключевых элементов и базового контента."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_res_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Slow Resources через меню ---
    with allure.step("2. Переход на страницу Slow Resources через меню"):
        user.click_element(MainPageElms.LINK_SLOWREST)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = SlowResPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        example_block_locator = page.locator(elms.EXAMPLE_BLOCK)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/slow" in page.url, f"Ожидался URL с '/slow', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости основных элементов ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок страницы 'Slow Resources' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка наличия основного блока контента ---
    with allure.step("6. Проверка наличия блока примера"):
        assert example_block_locator.is_visible(), "Блок примера не найден"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/slow_res_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Slow Resources",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Блок примера: найден\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Slow Resources",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("\n" + "="*40)
        print("✅ Страница Slow Resources успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {desc_locator.inner_text()}")
        print(f"📊 Блок примера: виден")
        print(f"⚙️ Вспомогательные элементы: все найдены")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")
        print("="*40 + "\n")