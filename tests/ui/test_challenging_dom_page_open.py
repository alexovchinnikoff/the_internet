# tests/ui/test_challenging_dom_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.chal_dom_page import ChalDomPageElms


@allure.feature("Работа со сложными DOM-структурами")
@allure.story("Проверка страницы Challenging DOM")
@allure.title("Тест: Открытие страницы Challenging DOM и валидация сложной структуры")
@allure.description(
    "Сценарий теста: "
    "1. Переход на главную страницу и навигация к странице Challenging DOM. "
    "2. Инициализация всех локаторов элементов страницы (заголовки, кнопки, таблица, канвас). "
    "3. Валидация URL и видимости основных элементов (заголовок, текст). "
    "4. Детальная проверка структуры таблицы: количество строк, ячеек, заголовков. "
    "5. Проверка наличия и количества ссылок (Edit/Delete). "
    "6. Проверка наличия канваса. "
    "7. Фиксация результата (скриншот и детали состояния)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_chal_dom_page_open(page: Page):
    # Инициализируем объект User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Challenging DOM"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_CHALDOM)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов элементов страницы"):
        elms = ChalDomPageElms()

        # Основные элементы
        page_header = page.locator(elms.PAGE_HEADER)
        page_text = page.locator(elms.PAGE_TEXT)

        # Кнопки
        button_upper = page.locator(elms.BUTTON_UPPER)
        button_middle = page.locator(elms.BUTTON_MIDDLE)
        button_lower = page.locator(elms.BUTTON_LOWER)
        buttons = page.locator(elms.BUTTONS)

        # Таблица
        table = page.locator(elms.TABLE)
        thead = page.locator(elms.THEAD)
        thead_row = page.locator(elms.THEAD_ROW)
        thead_headers = page.locator(elms.THEAD_HEADERS)

        # Заголовки столбцов (ячейки шапки)
        header_0 = page.locator(elms.LOREM)
        header_1 = page.locator(elms.IPSUM)
        header_2 = page.locator(elms.DOLOR)
        header_3 = page.locator(elms.SIT)
        header_4 = page.locator(elms.AMET)
        header_5 = page.locator(elms.DICERET)
        header_6 = page.locator(elms.ACTION)

        # Тело таблицы
        table_body = page.locator(elms.TABLE_BODY)
        table_body_rows = page.locator(elms.TABLE_BODY_ROWS)
        table_body_headers = page.locator(elms.TABLE_BODY_HEADERS)

        # Ссылки в таблице
        href_edit = page.locator(elms.HREF_EDIT)
        href_delete = page.locator(elms.HREF_DELETE)

        # Канвас
        page_canvas = page.locator(elms.PAGE_CANVAS)

    with allure.step("3. Проверка URL и основных элементов"):
        assert "/challenging_dom" in page.url, "Неверный URL страницы"
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert page_text.is_visible(), "Текст страницы не виден"

    with allure.step("4. Проверка кнопок и их количества"):
        assert button_upper.is_visible(), "Кнопка Upper не видна"
        assert button_middle.is_visible(), "Кнопка Middle не видна"
        assert button_lower.is_visible(), "Кнопка Lower не видна"
        assert buttons.count() == 3, "Количество кнопок не соответствует ожидаемому (должно быть 3)"

    with allure.step("5. Проверка структуры таблицы (шапка)"):
        assert table.is_visible(), "Таблица не видна"
        assert table.count() == 1, "Количество таблиц не соответствует ожидаемому (должно быть 1)"
        assert thead.count() == 1, "Количество шапок в таблице не соответствует ожидаемому (должно быть 1)"
        assert thead_row.count() == 1, "Количество рядов в шапке таблицы не соответствует ожидаемому (должно быть 1)"
        assert thead_headers.count() == 7, "Количество ячеек в шапке таблицы не соответствует ожидаемому (должно быть 7)"

    with allure.step("6. Проверка структуры таблицы (тело)"):
        assert table_body.count() == 1, "Количество тел таблицы не соответствует ожидаемому (должно быть 1)"
        assert table_body_rows.count() == 10, "Количество рядов в теле таблицы не соответствует ожидаемому (должно быть 10)"
        assert table_body_headers.count() == 70, "Количество ячеек в теле таблицы не соответствует ожидаемому (должно быть 70)"

    with allure.step("7. Проверка ссылок (Edit/Delete) в таблице"):
        assert href_edit.count() == 10, "Количество ссылок 'Редактировать' не соответствует ожидаемому (должно быть 10)"
        assert href_delete.count() == 10, "Количество ссылок 'Удалить' не соответствует ожидаемому (должно быть 10)"

    with allure.step("8. Проверка канваса"):
        assert page_canvas.is_visible(), "Канвас не виден"
        assert page_canvas.count() == 1, "Количество канвасов не соответствует ожидаемому (должно быть 1)"

    with allure.step("9. Проверка видимости отдельных заголовков столбцов"):
        assert header_0.is_visible(), "Заголовок столбца 'Lorem' не виден"
        assert header_1.is_visible(), "Заголовок столбца 'Ipsum' не виден"
        assert header_2.is_visible(), "Заголовок столбца 'Dolor' не виден"
        assert header_3.is_visible(), "Заголовок столбца 'Sit' не виден"
        assert header_4.is_visible(), "Заголовок столбца 'Amet' не виден"
        assert header_5.is_visible(), "Заголовок столбца 'Diceret' не виден"
        assert header_6.is_visible(), "Заголовок столбца 'Action' не виден"

    with allure.step("10. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/open_challenging_dom_page_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="challenging_dom_screenshot",
                           attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Текст: {page_text.inner_text()}\n"
            f"Кнопок: {buttons.count()}\n"
            f"Таблиц: {table.count()}, Строк в теле: {table_body_rows.count()}, Ячеек в теле: {table_body_headers.count()}\n"
            f"Ссылок Edit: {href_edit.count()}, Ссылок Delete: {href_delete.count()}\n"
            f"Канвасов: {page_canvas.count()}"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Виден текст страницы: {page_text.inner_text()}")
        print(f"📄 Видны {buttons.count()} ссылки стилизованные под кнопки")
        print(
            f"📄 Видна {table.count()} таблица с {thead.count()} шапкой и {table_body_rows.count()} рядами, {thead_headers.count()} столбцами")
        print("⏳ Ожидание 1,5 секунд...")
        print("📸 Скриншот сохранён как 'open_challenging_dom_page_screenshot.png'")