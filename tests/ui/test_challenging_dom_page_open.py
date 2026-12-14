# tests/ui/test_challenging_dom_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.chal_dom_page import ChalDomPageElms


@allure.feature("Challenging DOM Page")
@allure.story("Проверка навигации и сложной структуры страницы Challenging DOM")
@allure.title("Тест: Открытие страницы Challenging DOM и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Challenging DOM:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Наличие и количество кнопок (3 шт.).\n"
    "5. Детальная проверка структуры таблицы: количество строк, ячеек, заголовков.\n"
    "6. Проверка наличия и количества ссылок (Edit/Delete).\n"
    "7. Проверка наличия канваса.\n"
    "8. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (клики, удаление строк, редактирование) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_chal_dom_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Challenging DOM:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие и количество кнопок, таблицы, ссылок и канваса.

    Проверка интерактивного поведения (работа с таблицей, клики) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Challenging DOM ---
    with allure.step("Клик по ссылке для перехода на страницу Challenging DOM"):
        user.click_element(MainPageElms.LINK_CHALDOM)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = ChalDomPageElms()

        # Основные элементы
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        # Кнопки
        button_upper_locator = page.locator(elms.BUTTON_UPPER)
        button_middle_locator = page.locator(elms.BUTTON_MIDDLE)
        button_lower_locator = page.locator(elms.BUTTON_LOWER)
        buttons_locator = page.locator(elms.BUTTONS)

        # Таблица
        table_locator = page.locator(elms.TABLE)
        thead_locator = page.locator(elms.THEAD)
        thead_row_locator = page.locator(elms.THEAD_ROW)
        thead_headers_locator = page.locator(elms.THEAD_HEADERS)

        # Заголовки столбцов (ячейки шапки)
        header_lorem_locator = page.locator(elms.LOREM)
        header_ipsum_locator = page.locator(elms.IPSUM)
        header_dolor_locator = page.locator(elms.DOLOR)
        header_sit_locator = page.locator(elms.SIT)
        header_amet_locator = page.locator(elms.AMET)
        header_diceret_locator = page.locator(elms.DICERET)
        header_action_locator = page.locator(elms.ACTION)

        # Тело таблицы
        table_body_locator = page.locator(elms.TABLE_BODY)
        table_body_rows_locator = page.locator(elms.TABLE_BODY_ROWS)
        table_body_cells_locator = page.locator(elms.TABLE_BODY_HEADERS)

        # Ссылки в таблице
        href_edit_locator = page.locator(elms.HREF_EDIT)
        href_delete_locator = page.locator(elms.HREF_DELETE)

        # Канвас
        canvas_locator = page.locator(elms.CANVAS)

    # --- Шаг 4: Валидация URL и основных элементов ---
    with allure.step("Проверка корректности URL и видимости основных элементов"):
        # Проверяем URL
        assert "/challenging_dom" in page.url, f"Ожидался URL с '/challenging_dom', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем описание
        assert description_locator.count() > 0, "Описание страницы отсутствует в DOM"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Проверка кнопок и их количества ---
    with allure.step("Проверка кнопок и их количества"):
        assert button_upper_locator.count() > 0, "Кнопка Upper отсутствует в DOM"
        assert button_upper_locator.is_visible(), "Кнопка Upper не видна"

        assert button_middle_locator.count() > 0, "Кнопка Middle отсутствует в DOM"
        assert button_middle_locator.is_visible(), "Кнопка Middle не видна"

        assert button_lower_locator.count() > 0, "Кнопка Lower отсутствует в DOM"
        assert button_lower_locator.is_visible(), "Кнопка Lower не видна"

        buttons_count = buttons_locator.count()
        assert buttons_count == 3, f"Количество кнопок ({buttons_count}) не соответствует ожидаемому (должно быть 3)"

    # --- Шаг 6: Проверка структуры таблицы (шапка) ---
    with allure.step("Проверка структуры таблицы (шапка)"):
        assert table_locator.count() == 1, "Количество таблиц не соответствует ожидаемому (должно быть 1)"
        assert table_locator.is_visible(), "Таблица не видна"

        assert thead_locator.count() == 1, "Количество шапок в таблице не соответствует ожидаемому (должно быть 1)"
        assert thead_row_locator.count() == 1, "Количество рядов в шапке таблицы не соответствует ожидаемому (должно быть 1)"

        headers_count = thead_headers_locator.count()
        assert headers_count == 7, f"Количество ячеек в шапке таблицы ({headers_count}) не соответствует ожидаемому (должно быть 7)"

        # Проверяем видимость отдельных заголовков столбцов
        assert header_lorem_locator.is_visible(), "Заголовок столбца 'Lorem' не виден"
        assert header_ipsum_locator.is_visible(), "Заголовок столбца 'Ipsum' не виден"
        assert header_dolor_locator.is_visible(), "Заголовок столбца 'Dolor' не виден"
        assert header_sit_locator.is_visible(), "Заголовок столбца 'Sit' не виден"
        assert header_amet_locator.is_visible(), "Заголовок столбца 'Amet' не виден"
        assert header_diceret_locator.is_visible(), "Заголовок столбца 'Diceret' не виден"
        assert header_action_locator.is_visible(), "Заголовок столбца 'Action' не виден"

    # --- Шаг 7: Проверка структуры таблицы (тело) ---
    with allure.step("Проверка структуры таблицы (тело)"):
        assert table_body_locator.count() == 1, "Количество тел таблицы не соответствует ожидаемому (должно быть 1)"

        rows_count = table_body_rows_locator.count()
        assert rows_count == 10, f"Количество рядов в теле таблицы ({rows_count}) не соответствует ожидаемому (должно быть 10)"

        cells_count = table_body_cells_locator.count()
        # 10 строк * 7 столбцов = 70 ячеек
        assert cells_count == 70, f"Количество ячеек в теле таблицы ({cells_count}) не соответствует ожидаемому (должно быть 70)"

    # --- Шаг 8: Проверка ссылок (Edit/Delete) в таблице ---
    with allure.step("Проверка ссылок (Edit/Delete) в таблице"):
        edit_count = href_edit_locator.count()
        assert edit_count == 10, f"Количество ссылок 'Редактировать' ({edit_count}) не соответствует ожидаемому (должно быть 10)"

        delete_count = href_delete_locator.count()
        assert delete_count == 10, f"Количество ссылок 'Удалить' ({delete_count}) не соответствует ожидаемому (должно быть 10)"

    # --- Шаг 9: Проверка канваса ---
    with allure.step("Проверка канваса"):
        canvas_count = canvas_locator.count()
        assert canvas_count == 1, f"Количество канвасов ({canvas_count}) не соответствует ожидаемому (должно быть 1)"
        assert canvas_locator.is_visible(), "Канвас не виден"

    # --- Шаг 10: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {'ВИДНО' if description_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Кнопок: {buttons_count}\n"
            f"Таблиц: {table_locator.count()}, Строк в теле: {rows_count}, Ячеек в теле: {cells_count}\n"
            f"Ссылок Edit: {edit_count}, Ссылок Delete: {delete_count}\n"
            f"Канвасов: {canvas_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Challenging DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 11: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "chal_dom_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Challenging DOM Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 12: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Challenging DOM загружена корректно\n"
            "✓ URL соответствует ожидаемому (/challenging_dom)\n"
            "✓ Заголовок и описание видны\n"
            "✓ Все 3 кнопки присутствуют и видны\n"
            "✓ Таблица имеет корректную структуру (10 строк, 7 столбцов)\n"
            "✓ Ссылки Edit и Delete присутствуют в ожидаемом количестве (по 10 шт.)\n"
            "✓ Канвас присутствует и виден\n"
            "⚠️ Проверка интерактивного поведения (работа с таблицей, клики) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Challenging DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Challenging DOM успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"🔘 Кнопок: {buttons_count}")
    debug_print(f"📊 Таблица: {table_locator.count()} шт., строк: {rows_count}, ячеек: {cells_count}")
    debug_print(f"🖊️ Ссылок Edit: {edit_count}, Ссылок Delete: {delete_count}")
    debug_print(f"🎨 Канвас: {'НАЙДЕН И ВИДЕН' if canvas_locator.is_visible() else 'НЕ НАЙДЕН ИЛИ НЕ ВИДЕН'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")