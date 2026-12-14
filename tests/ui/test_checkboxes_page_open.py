# tests/ui/test_checkboxes_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.checkboxes_page import CheckBoxesPage, CheckBoxesPageElms

@allure.feature("Checkboxes Page")
@allure.story("Проверка навигации и базовых элементов страницы Checkboxes")
@allure.title("Тест: Открытие страницы Checkboxes и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Checkboxes:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка страницы.\n"
    "4. Наличие и количество чекбоксов (должно быть 2).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (установка/снятие галочек) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_checkboxes_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Checkboxes:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие и количество чекбоксов.

    Проверка интерактивного поведения (работа с чекбоксами) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Checkboxes ---
    with allure.step("Клик по ссылке для перехода на страницу Checkboxes"):
        user.click_element(MainPageElms.LINK_CHECKBOXES)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = CheckBoxesPageElms()

        header_locator = page.locator(elms.HEADER)
        checkboxes_locator = page.locator(elms.CHECKBOXES)
        checked_checkboxes_locator = page.locator(elms.CHECKED_CHECKBOXES)
        upper_checkbox_locator = page.locator(elms.CHECKBOX_UPPER)
        lower_checkbox_locator = page.locator(elms.CHECKBOX_LOWER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/checkboxes" in page.url, f"Ожидался URL с '/checkboxes', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем общее количество чекбоксов
        checkboxes_count = checkboxes_locator.count()
        assert checkboxes_count == 2, f"Количество чекбоксов ({checkboxes_count}) не соответствует ожидаемому (должно быть 2)"

        # Дополнительно проверяем, что оба чекбокса найдены по отдельным локаторам
        assert upper_checkbox_locator.count() == 1, "Верхний чекбокс не найден в DOM"
        assert lower_checkbox_locator.count() == 1, "Нижний чекбокс не найден в DOM"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Количество чекбоксов: {checkboxes_count}\n"
            f"Верхний чекбокс: {'НАЙДЕН' if upper_checkbox_locator.count() == 1 else 'НЕ НАЙДЕН'}\n"
            f"Нижний чекбокс: {'НАЙДЕН' if lower_checkbox_locator.count() == 1 else 'НЕ НАЙДЕН'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Checkboxes",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "checkboxes_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Checkboxes Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Checkboxes загружена корректно\n"
            "✓ URL соответствует ожидаемому (/checkboxes)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Количество чекбоксов соответствует ожидаемому (2)\n"
            "✓ Оба чекбокса (верхний и нижний) присутствуют в DOM\n"
            "⚠️ Проверка интерактивного поведения (работа с чекбоксами) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Checkboxes",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Checkboxes успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"🔘 Количество чекбоксов: {checkboxes_count}")
    debug_print(f"🔘 Верхний чекбокс: {'НАЙДЕН' if upper_checkbox_locator.count() == 1 else 'НЕ НАЙДЕН'}")
    debug_print(f"🔘 Нижний чекбокс: {'НАЙДЕН' if lower_checkbox_locator.count() == 1 else 'НЕ НАЙДЕН'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")