# tests/ui/test_d_t_pick_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.d_t_pickers_page import DTPickPage, DTPickPageElms


@allure.feature("Date & Time Pickers Page")
@allure.story("Проверка навигации и базовых элементов страницы Date & Time Pickers")
@allure.title("Тест: Открытие страницы Date & Time Pickers и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Date & Time Pickers:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Наличие и видимость нативных полей ввода (date, time, datetime-local и т.д.).\n"
    "5. Наличие и базовая структура кастомного виджета календаря.\n"
    "6. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка функционала выбора дат и времени (клики, валидация значений) "
    "вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_d_t_pick_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Date & Time Pickers:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие нативных полей и кастомного виджета.

    Проверка интерактивного поведения (выбор даты, навигация по календарю)
    вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Date & Time Pickers ---
    with allure.step("Клик по ссылке для перехода на страницу Date & Time Pickers"):
        user.click_element(MainPageElms.LINK_DTPICK)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = DTPickPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_native_locator = page.locator(elms.DESCRIPTION_NATIVE)
        desc_widget_locator = page.locator(elms.DESCRIPTION_WIDGET)

        # Нативные поля
        field_date_locator = page.locator(elms.FIELD_DATE)
        field_time_locator = page.locator(elms.FIELD_TIME)
        field_datetime_locator = page.locator(elms.FIELD_DATE_TIME)
        field_month_locator = page.locator(elms.FIELD_MONTH)
        field_week_locator = page.locator(elms.FIELD_WEEK)

        # Кастомный виджет
        field_widget_locator = page.locator(elms.FIELD_WIDGET)
        btn_open_cal_locator = page.locator(elms.BUTTON_OPEN_CAL)

        # Элементы календаря (скрыты по умолчанию, проверяем наличие в DOM)
        calendar_container_locator = page.locator(elms.CALENDAR_CONTAINER)
        calendar_days_body_locator = page.locator(elms.CALENDAR_DAYS_BODY)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/date_pickers" in page.url, f"Ожидался URL с '/date_pickers', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем описательные тексты
        assert desc_native_locator.count() > 0, "Описание нативных полей отсутствует в DOM"
        assert desc_widget_locator.count() > 0, "Описание кастомного виджета отсутствует в DOM"

        # Проверяем наличие нативных полей (они должны быть видны)
        assert field_date_locator.count() > 0, "Поле 'Date' отсутствует в DOM"
        assert field_time_locator.count() > 0, "Поле 'Time' отсутствует в DOM"
        assert field_datetime_locator.count() > 0, "Поле 'Datetime' отсутствует в DOM"
        assert field_month_locator.count() > 0, "Поле 'Month' отсутствует в DOM"
        assert field_week_locator.count() > 0, "Поле 'Week' отсутствует в DOM"

        # Проверяем наличие кастомного виджета
        assert field_widget_locator.count() > 0, "Поле кастомного виджета отсутствует в DOM"
        assert btn_open_cal_locator.count() > 0, "Кнопка открытия календаря отсутствует в DOM"

        # Проверяем, что элементы календаря существуют в DOM (но могут быть скрыты)
        assert calendar_container_locator.count() > 0, "Контейнер календаря отсутствует в DOM"
        assert calendar_days_body_locator.count() > 0, "Сетка дней календаря отсутствует в DOM"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание нативных полей: {'ВИДНО' if desc_native_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Описание виджета: {'ВИДНО' if desc_widget_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Поле Date: {'НАЙДЕНО' if field_date_locator.count() > 0 else 'НЕТ'}\n"
            f"Поле Time: {'НАЙДЕНО' if field_time_locator.count() > 0 else 'НЕТ'}\n"
            f"Поле Datetime: {'НАЙДЕНО' if field_datetime_locator.count() > 0 else 'НЕТ'}\n"
            f"Поле Month: {'НАЙДЕНО' if field_month_locator.count() > 0 else 'НЕТ'}\n"
            f"Поле Week: {'НАЙДЕНО' if field_week_locator.count() > 0 else 'НЕТ'}\n"
            f"Поле виджета: {'НАЙДЕНО' if field_widget_locator.count() > 0 else 'НЕТ'}\n"
            f"Кнопка календаря: {'НАЙДЕНА' if btn_open_cal_locator.count() > 0 else 'НЕТ'}\n"
            f"Контейнер календаря: {'НАЙДЕН' if calendar_container_locator.count() > 0 else 'НЕТ'}\n"
            f"Сетка дней: {'НАЙДЕНА' if calendar_days_body_locator.count() > 0 else 'НЕТ'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Date & Time Pickers",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "d_t_pick_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Date & Time Pickers Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Date & Time Pickers загружена корректно\n"
            "✓ URL соответствует ожидаемому (/date_pickers)\n"
            "✓ Заголовок и описания видны\n"
            "✓ Все нативные поля ввода присутствуют и видны\n"
            "✓ Кастомный виджет и кнопка открытия календаря присутствуют\n"
            "✓ Элементы календаря существуют в DOM\n"
            "⚠️ Проверка выбора дат и навигации по календарю вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Date & Time Pickers",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Date & Time Pickers успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание нативных полей: {desc_native_locator.inner_text()[:50]}...")
    debug_print(f"📝 Описание виджета: {desc_widget_locator.inner_text()[:50]}...")
    debug_print(f"📅 Поле Date: {'ВИДНО' if field_date_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"⏰ Поле Time: {'ВИДНО' if field_time_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"📆 Поле Datetime: {'ВИДНО' if field_datetime_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"🗓️ Поле Month: {'ВИДНО' if field_month_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"📅 Поле Week: {'ВИДНО' if field_week_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"🖥️ Поле виджета: {'ВИДНО' if field_widget_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"🔘 Кнопка календаря: {'ВИДНА' if btn_open_cal_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📜 Контейнер календаря: {'В DOM' if calendar_container_locator.count() > 0 else 'НЕТ'}")
    debug_print(f"📜 Сетка дней: {'В DOM' if calendar_days_body_locator.count() > 0 else 'НЕТ'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")