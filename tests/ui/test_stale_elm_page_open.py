# tests/ui/test_stale_elm_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.stale_elm_page import StaleElmPageElms


@allure.feature("Stale Element")
@allure.story("Базовая проверка страницы stale element")
@allure.title("Тест: Переход на страницу Stale Element и валидация контента")
@allure.description(
    "Проверяет переход на страницу stale element с главной страницы, "
    "корректность URL и наличие ключевых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_stale_elm_page_open(page: Page,screenshot_dir, debug_print):
    """
    Базовый сценарий:
    - Переход с главной страницы.
    - Проверка URL.
    - Проверка видимости заголовка, описания и начального состояния.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Stale Element ---
    with allure.step("2. Переход на страницу Stale Element через меню"):
        user.click_element(MainPageElms.LINK_STALEELM)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = StaleElmPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        render_count_locator = page.locator(elms.RENDER_COUNT)
        timer_status_locator = page.locator(elms.TIMER_STATUS)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/stale_element" in page.url, f"Ожидался URL с '/stale_element', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости и начального состояния ---
    with allure.step("5. Проверка видимости элементов и начального состояния"):
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

        # Проверка начального текста счётчика
        initial_count_text = render_count_locator.inner_text().strip()
        assert initial_count_text == "Rebuilt 0 times", f"Некорректный начальный счётчик: {initial_count_text}"

        # Проверка статуса таймера
        timer_text = timer_status_locator.inner_text().strip()
        assert timer_text == "Timer: off", f"Статус таймера некорректен: {timer_text}"

        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Счётчик перерисовок: {initial_count_text}\n"
            f"Статус таймера: {timer_text}",
            name="Детали состояния страницы",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Фиксация визуального состояния (Скриншот) ---
    with allure.step("6. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"stale_elm_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Stale Element",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("7. Тест завершён успешно"):
        allure.attach(
            "✓ Страница загружена корректно\n"
            "✓ URL соответствует ожидаемому (/stale_element)\n"
            "✓ Заголовок и описание видны\n"
            "✓ Начальное состояние (счётчик 0, таймер off) подтверждено\n"
            "✓ Скриншот сохранён",
            name="Итог проверки",
            attachment_type=allure.attachment_type.TEXT
        )
    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"✅ Страница успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: '{header_locator.inner_text().strip()}'")
    debug_print(f"📝 Описание: '{desc_locator.inner_text().strip()}'")

    debug_print("\n🔍 Текущее состояние элементов:")
    debug_print(f"   - Счётчик перерисовок: '{initial_count_text}' (Ожидалось: 'Rebuilt 0 times')")
    debug_print(f"   - Статус таймера: '{timer_text}' (Ожидалось: 'Timer: off')")

    # Дополнительная проверка: убедимся, что элементы действительно найдены в DOM
    debug_print(f"\n📦 Наличие в DOM:")
    debug_print(f"   - Заголовок: {'✅ НАЙДЕН' if header_locator.count() > 0 else '❌ НЕ НАЙДЕН'}")
    debug_print(f"   - Описание: {'✅ НАЙДЕН' if desc_locator.count() > 0 else '❌ НЕ НАЙДЕН'}")
    debug_print(f"   - Счётчик: {'✅ НАЙДЕН' if render_count_locator.count() > 0 else '❌ НЕ НАЙДЕН'}")
    debug_print(f"   - Таймер: {'✅ НАЙДЕН' if timer_status_locator.count() > 0 else '❌ НЕ НАЙДЕН'}")

    debug_print("\n🆗 Статус: Все базовые проверки пройдены")