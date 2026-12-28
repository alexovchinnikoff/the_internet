# tests/ui/test_drag_drop_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.drag_drop_page import DragNDropPageElms

@allure.feature("Drag and Drop Page")
@allure.story("Проверка навигации и базовых элементов страницы Drag and Drop")
@allure.title("Тест: Открытие страницы Drag and Drop и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Drag and Drop:\n"
    "1. Переход на страницу Drag and Drop с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и контейнеров‑целей для перетаскивания.\n"
    "4. Наличие и видимость контейнеров (A и B).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка функционала перетаскивания (drag & drop) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_drag_drop_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Drag and Drop:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие контейнеров‑целей для перетаскивания.

    Проверка функционала drag & drop вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Drag and Drop ---
    with allure.step("Клик по ссылке для перехода на страницу Drag and Drop"):
        user.click_element(MainPageElms.LINK_DRAGNDROP)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Drag and Drop"):
        elms = DragNDropPageElms()

        header_locator = page.locator(elms.HEADER)
        left_target_locator = page.locator(elms.DRAG_TARGET_LEFT)
        right_target_locator = page.locator(elms.DRAG_TARGET_RIGHT)
        containers_locator = page.locator(elms.ALL_DRAG_CONTAINERS)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/drag_and_drop" in page.url, f"Ожидался URL с '/drag_and_drop', но получен: {page.url}"

        # Проверяем видимость заголовка
        assert header_locator.is_visible(), "Заголовок страницы не отображается"

        # Проверяем видимость контейнеров‑целей
        assert left_target_locator.is_visible(), "Контейнер‑цель слева (column-a) не виден"
        assert right_target_locator.is_visible(), "Контейнер‑цель справа (column-b) не виден"

        # Проверяем количество контейнеров
        containers_count = containers_locator.count()
        assert containers_count == 2, f"Найдено контейнеров: {containers_count}. Ожидалось 2."

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Контейнер‑цель слева (A): {'ВИДЕН' if left_target_locator.is_visible() else 'НЕ ВИДЕН'}\n"
            f"Контейнер‑цель справа (B): {'ВИДЕН' if right_target_locator.is_visible() else 'НЕ ВИДЕН'}\n"
            f"Количество контейнеров: {containers_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Drag and Drop",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"drag_drop_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Drag and Drop Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Drag and Drop загружена корректно\n"
            "✓ URL соответствует ожидаемому (/drag_and_drop)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Контейнеры‑цели для перетаскивания (A и B) видны\n"
            "✓ Найдено 2 контейнера\n"
            "⚠️ Проверка функционала drag & drop вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Drag and Drop",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Drag and Drop успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"🔽 Контейнер‑цель A (слева): {'ВИДЕН' if left_target_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"🔽 Контейнер‑цель B (справа): {'ВИДЕН' if right_target_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"⚙️ Количество контейнеров: {containers_count}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")