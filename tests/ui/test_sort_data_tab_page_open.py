# tests/ui/test_sort_data_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.sort_data_tab_page import SortDataTabPageElms


@allure.feature("Sortable Data Tables")
@allure.story("Базовая проверка страницы таблиц данных")
@allure.title("Тест: Открытие страницы сортируемых таблиц и валидация контента")
@allure.description(
    "Проверяет переход на страницу Data Tables с главной страницы, "
    "корректность URL, наличие обеих таблиц, заголовков и базовых данных."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_sort_data_tab_page_open(page: Page,screenshot_dir, debug_print):
    """
    Базовый сценарий проверки страницы Data Tables:
    - переход с главной страницы;
    - валидация URL;
    - проверка видимости заголовков и обеих таблиц;
    - проверка наличия данных в строках;
    - фиксация результатов в отчёте Allure.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Data Tables через меню ---
    with allure.step("2. Переход на страницу Data Tables через меню"):
        user.click_element(MainPageElms.LINK_SORTDATA)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = SortDataTabPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)

        # Заголовки примеров
        ex1_header_locator = page.locator(elms.EXAMPLE_1_HEADER)
        ex2_header_locator = page.locator(elms.EXAMPLE_2_HEADER)

        # Таблицы
        table1_locator = page.locator(elms.TABLE_1)
        table2_locator = page.locator(elms.TABLE_2)

        # Элементы для проверки данных (строки и ячейки)
        row_smith_t1 = page.locator(elms.TABLE_1_ROW_SMITH)
        cell_smith_last = page.locator(elms.TABLE_1_SMITH_LAST_NAME)
        cell_smith_first = page.locator(elms.TABLE_1_SMITH_FIRST_NAME)
        cell_smith_email = page.locator(elms.TABLE_1_SMITH_EMAIL)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/tables" in page.url, f"Ожидался URL с '/tables', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости основных элементов и структуры ---
    with allure.step("5. Проверка видимости заголовков и структуры страницы"):
        assert header_locator.is_visible(), "Заголовок страницы 'Data Tables' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

        assert ex1_header_locator.is_visible(), "Заголовок примера 1 не виден"
        assert ex2_header_locator.is_visible(), "Заголовок примера 2 не виден"

    # --- Шаг 6: Проверка наличия и базовой структуры таблиц ---
    with allure.step("6. Проверка наличия обеих таблиц и их строк"):
        assert table1_locator.is_visible(), "Таблица 1 (без классов) не найдена"
        assert table2_locator.is_visible(), "Таблица 2 (с классами) не найдена"

        # Проверяем, что в таблицах есть строки
        rows_t1_count = table1_locator.locator("tbody tr").count()
        rows_t2_count = table2_locator.locator("tbody tr").count()

        assert rows_t1_count > 0, f"В Таблице 1 нет строк. Найдено: {rows_t1_count}"
        assert rows_t2_count > 0, f"В Таблице 2 нет строк. Найдено: {rows_t2_count}"

    # --- Шаг 7: Проверка конкретных данных (валидация контента) ---
    with allure.step("7. Проверка корректности данных в строке Smith (Таблица 1)"):
        # Убеждаемся, что строка Smith существует
        assert row_smith_t1.is_visible(), "Строка с фамилией Smith не найдена в Таблице 1"

        last_name = cell_smith_last.inner_text().strip()
        first_name = cell_smith_first.inner_text().strip()
        email = cell_smith_email.inner_text().strip()

        assert last_name == "Smith", f"Некорректная фамилия: {last_name}"
        assert first_name == "John", f"Некорректное имя: {first_name}"
        assert email == "jsmith@gmail.com", f"Некорректный email: {email}"

        allure.attach(
            f"Данные строки Smith:\n"
            f"Фамилия: {last_name}\n"
            f"Имя: {first_name}\n"
            f"Email: {email}",
            name="Проверенные данные строки Smith",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"sort_data_tab_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Data Tables",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Статус: Страница загружена корректно\n"
            f"Таблицы: 1 и 2 найдены\n"
            f"Данные строки Smith: Валидированы\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Data Tables",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Data Tables успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"📊 Таблица 1 (строк): {rows_t1_count}")
    debug_print(f"📊 Таблица 2 (строк): {rows_t2_count}")
    debug_print(f"👨‍💼 Строка Smith - Фамилия: {last_name}")
    debug_print(f"👨‍💼 Строка Smith - Имя: {first_name}")
    debug_print(f"✉️ Строка Smith - Email: {email}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")