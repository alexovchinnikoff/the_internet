# tests/ui/test_hovers_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.hovers_page import HoversPageElms, HoversPage

@allure.feature("Hovers")
@allure.story("Базовая проверка страницы Hovers")
@allure.title("Тест: Открытие страницы Hovers и валидация контента")
@allure.description(
    "Проверяет переход на страницу Hovers через меню, корректность URL, "
    "видимость заголовка, описания и наличие всех элементов аватаров."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_hovers_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Hovers через меню ---
    with allure.step("2. Переход на страницу Hovers через меню"):
        user.click_element(MainPageElms.LINK_HOVERS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация элементов страницы"):
        elms = HoversPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        avatars_locator = page.locator(elms.FIGURE_CONTAINERS)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/hovers" in page.url, f"Ожидался URL с '/hovers', но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=5000)
        description_locator.wait_for(state="visible", timeout=5000)

        assert header_locator.is_visible(), "Заголовок 'Hovers' не виден"
        assert description_locator.is_visible(), "Описание функциональности не видно"

        header_text = header_locator.inner_text()
        description_text = description_locator.inner_text()

    # --- Шаг 6: Проверка количества аватаров ---
    with allure.step("6. Проверка количества контейнеров с аватарами"):
        avatar_count = avatars_locator.count()
        assert avatar_count == 3, f"Ожидалось 3 аватара, но найдено: {avatar_count}"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 8: Создание скриншота ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"hovers_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Hovers",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Формирование отчёта ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Описание: {description_text}\n"
            f"Количество аватаров: {avatar_count}\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Hovers",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Hovers успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📝 Описание: {description_text}")
    debug_print(f"👤 Количество аватаров: {avatar_count}")
    debug_print(f"📸 Скриншот: {screenshot_path}")