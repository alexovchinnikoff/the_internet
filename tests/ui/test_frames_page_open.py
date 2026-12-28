# tests/ui/test_frames_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.frames_page import FramesPageElms, FramesPage

@allure.feature("Frames")
@allure.story("Базовая проверка страницы Frames")
@allure.title("Тест: Открытие страницы Frames и валидация контента")
@allure.description(
    "Проверяет переход на страницу Frames через меню, корректность URL, "
    "видимость заголовка, контейнера контента и ключевых ссылок."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_frames_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Frames через меню ---
    with allure.step("2. Переход на страницу Frames через меню"):
        user.click_element(MainPageElms.LINK_FRAMES)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("3. Локализация элементов страницы"):
        elms = FramesPageElms()

        header_locator = page.locator(elms.HEADER)
        container_locator = page.locator(elms.CONTENT_CONTAINER)
        nested_frames_link_locator = page.locator(elms.LINK_NESTED_FRAMES)
        iframe_link_locator = page.locator(elms.LINK_IFRAME)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/frames" in page.url, "Неверный URL: страница не перешла на /frames"

    # --- Шаг 5: Проверка заголовка ---
    with allure.step("5. Проверка видимости заголовка"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Frames' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка контейнера контента ---
    with allure.step("6. Проверка видимости контейнера контента"):
        container_locator.wait_for(state="visible", timeout=5000)
        assert container_locator.is_visible(), "Контейнер контента не виден"

    # --- Шаг 7: Проверка ссылок на подразделы ---
    with allure.step("7. Проверка видимости ссылок на подразделы"):
        assert nested_frames_link_locator.is_visible(), "Ссылка 'Nested Frames' не найдена"
        assert iframe_link_locator.is_visible(), "Ссылка 'iFrame' не найдена"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 9: Создание скриншота ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"frames_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Frames",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 10: Формирование отчёта ---
    with allure.step("10. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Контейнер контента: виден\n"
            f"Ссылка 'Nested Frames': видна\n"
            f"Ссылка 'iFrame': видна\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Frames",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Frames успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📁 Контейнер контента: виден")
    debug_print(f"🔗 Ссылка 'Nested Frames': видна")
    debug_print(f"🔗 Ссылка 'iFrame': видна")
    debug_print(f"📸 Скриншот: {screenshot_path}")