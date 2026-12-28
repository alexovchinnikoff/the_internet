# tests/ui/test_point_evs_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.point_evs_page import PointerEventsPageElms


@allure.feature("Pointer Events")
@allure.story("Базовая проверка страницы с виджетами pointer events")
@allure.title("Тест: Открытие страницы Pointer Events и валидация контента")
@allure.description(
    "Проверяет переход на страницу Pointer Events с главной страницы, "
    "корректность URL, видимость заголовка, описания и базовых элементов виджетов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_point_evs_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Pointer Events через меню ---
    with allure.step("2. Переход на страницу Pointer Events через меню"):
        # ИСПРАВЛЕНО: Используй правильное имя локатора из MainPageElms
        user.click_element(MainPageElms.LINK_POINTEVS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = PointerEventsPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)

        sortable_list_locator = page.locator(elms.SORTABLE_LIST)
        sortable_order_locator = page.locator(elms.SORTABLE_LIST_ORDER_TEXT)

        swipe_area_locator = page.locator(elms.SWIPE_AREA)
        swipe_result_locator = page.locator(elms.SWIPE_RESULT_TEXT)

        long_press_btn_locator = page.locator(elms.LONG_PRESS_BTN)
        long_press_result_locator = page.locator(elms.LONG_PRESS_RESULT_TEXT)

        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/pointer_events" in page.url, f"Ожидался URL с '/pointer_events', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок 'Pointer Events' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка начального состояния виджетов ---
    with allure.step("6. Проверка наличия и начального состояния виджетов"):
        # Сортируемый список
        assert sortable_list_locator.is_visible(), "Сортируемый список не виден"
        initial_order = sortable_order_locator.text_content()
        assert "First, Second, Third, Fourth" in initial_order, f"Некорректный начальный порядок списка: {initial_order}"

        # Зона свайпа
        assert swipe_area_locator.is_visible(), "Зона свайпа не видна"
        swipe_result = swipe_result_locator.text_content()
        # В начальном состоянии результат может быть пустым или содержать дефолтное сообщение
        assert swipe_result is not None, "Текст результата свайпа отсутствует"

        # Кнопка долгого нажатия
        assert long_press_btn_locator.is_visible(), "Кнопка долгого нажатия не видна"
        press_result = long_press_result_locator.text_content()
        assert press_result is not None, "Текст результата долгого нажатия отсутствует"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"pointer_events_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Pointer Events",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Начальный порядок списка: {initial_order}\n"
            f"Результат свайпа: {swipe_result}\n"
            f"Результат долгого нажатия: {press_result}\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Pointer Events",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Pointer Events успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"📋 Начальный порядок: {initial_order}")
    debug_print(f"📱 Зона свайпа: найдена")
    debug_print(f"🖱️ Кнопка long-press: найдена")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")