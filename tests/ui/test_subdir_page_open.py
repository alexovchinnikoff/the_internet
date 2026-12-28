# tests/ui/test_subdir_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.subdir_page import SubdirPageElms


@allure.feature("Subdirectories")
@allure.story("Базовая проверка страницы поддиректорий")
@allure.title("Тест: Переход на страницу поддиректорий и валидация базового контента")
@allure.description(
    "Проверяет переход на страницу поддиректорий с главной страницы, "
    "корректность URL и наличие ключевых элементов страницы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_subdir_page_open(page: Page,screenshot_dir, debug_print):
    """
    Базовый сценарий проверки страницы поддиректорий:
    - переход с главной страницы;
    - валидация URL;
    - проверка видимости ключевых элементов;
    - фиксация результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу поддиректорий ---
    with allure.step("2. Переход на страницу поддиректорий"):
        user.click_element(MainPageElms.LINK_SUBDIR)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов и проверка ключевых элементов ---
    with allure.step("3. Локализация и проверка видимости основных элементов страницы"):
        elms = SubdirPageElms()

        # Получаем локаторы для удобства
        header_locator = page.locator(elms.HEADER)
        location_label_locator = page.locator(elms.CURRENT_LOCATION_LABEL)
        location_path_locator = page.locator(elms.CURRENT_LOCATION_PATH)
        subdir_list_locator = page.locator(elms.SUBDIR_LIST)

        # Проверяем видимость основных блоков
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert location_label_locator.is_visible(), "Метка текущего местоположения не видна"
        assert location_path_locator.is_visible(), "Путь текущего местоположения не виден"
        assert subdir_list_locator.is_visible(), "Список поддиректорий не виден"

        # Сохраняем текст элементов для отчёта
        header_text = header_locator.inner_text().strip()
        current_path_text = location_path_locator.inner_text().strip()

        # Получаем количество элементов списка (для отладки)
        subdir_count = subdir_list_locator.count()

    # --- Шаг 4: Валидация URL и контента ---
    with allure.step("4. Проверка корректности URL и непустоты контента"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/subdirectories" in page.url, f"Ожидался URL с '/subdirectories', но получен: {page.url}"

        # Проверяем, что контент не пустой
        assert header_text, "Заголовок страницы поддиректорий пустой"
        assert current_path_text, "Текст текущего пути пустой"

        allure.attach(
            f"Текущий URL: {page.url}\n"
            f"Заголовок: '{header_text}'\n"
            f"Текущий путь: '{current_path_text}'",
            name="Проверяемый контент страницы поддиректорий",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Фиксация визуального состояния страницы ---
    with allure.step("5. Создание скриншота и прикрепление к отчёту"):
        screenshot_path = screenshot_dir /"subdir_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы поддиректорий",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт об успехе ---
    with allure.step("6. Тест завершён успешно: базовая проверка пройдена"):
        allure.attach(
            "✓ Страница поддиректорий загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Все ключевые элементы видны\n"
            "✓ Контент не пустой\n"
            "✓ Скриншот сохранён",
            name="Итог базовой проверки страницы",
            attachment_type=allure.attachment_type.TEXT
        )
    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Subdirectories успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: '{header_text}'")
    debug_print(f"🗺️ Текущий путь: '{current_path_text}'")
    debug_print(f"📂 Найдено элементов списка поддиректорий: {subdir_count}")
    if subdir_count == 0:
        debug_print("⚠️ ВНИМАНИЕ: Список поддиректорий пуст!")
    else:
        debug_print(f"🆗 Статус: Все базовые элементы присутствуют")