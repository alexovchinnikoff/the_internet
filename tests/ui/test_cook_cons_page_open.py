# tests/ui/test_cook_cons_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.cook_cons_page import CookConsPage, CookConsPageElms

@allure.feature("Cookie Consent Page")
@allure.story("Проверка навигации и базовых элементов страницы Cookie Consent")
@allure.title("Тест: Открытие страницы Cookie Consent и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Cookie Consent:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Наличие элементов управления согласием (баннер, статус, ссылка сброса).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (выбор согласия, работа баннера) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_cook_cons_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Cookie Consent:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие элементов управления согласием.

    Проверка интерактивного поведения (работа баннера, выбор согласия) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Cookie Consent ---
    with allure.step("Клик по ссылке для перехода на страницу Cookie Consent"):
        user.click_element(MainPageElms.LINK_COOKCONS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = CookConsPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        consent_status_locator = page.locator(elms.CONSENT_STATUS)
        reset_link_locator = page.locator(elms.RESET_LINK)
        cookie_banner_locator = page.locator(elms.COOKIE_BANNER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/cookie_consent" in page.url, f"Ожидался URL с '/cookie_consent', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем описание
        assert description_locator.count() > 0, "Описание страницы отсутствует в DOM"
        assert description_locator.is_visible(), "Описание страницы не видно"

        # Проверяем статус согласия
        assert consent_status_locator.count() > 0, "Элемент статуса согласия отсутствует в DOM"

        # Проверяем ссылку сброса
        assert reset_link_locator.count() > 0, "Ссылка сброса выбора отсутствует в DOM"
        assert reset_link_locator.is_visible(), "Ссылка сброса не видна"

        # Проверяем наличие баннера согласия
        assert cookie_banner_locator.count() > 0, "Баннер согласия отсутствует в DOM"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {'ВИДНО' if description_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Статус согласия: {'НАЙДЕН' if consent_status_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"Ссылка сброса: {'НАЙДЕНА И ВИДНА' if reset_link_locator.is_visible() else 'НЕ НАЙДЕНА ИЛИ НЕ ВИДНА'}\n"
            f"Баннер согласия: {'НАЙДЕН' if cookie_banner_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Cookie Consent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "cook_cons_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Cookie Consent Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Cookie Consent загружена корректно\n"
            "✓ URL соответствует ожидаемому (/cookie_consent)\n"
            "✓ Заголовок и описание видны\n"
            "✓ Элемент статуса согласия присутствует\n"
            "✓ Ссылка сброса присутствует и видна\n"
            "✓ Баннер согласия присутствует\n"
            "⚠️ Проверка интерактивного поведения (работа баннера, выбор согласия) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Cookie Consent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Cookie Consent успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"🔄 Статус согласия: {'ПРИСУТСТВУЕТ' if consent_status_locator.count() > 0 else 'ОТСУТСТВУЕТ'}")
    debug_print(f"⏩ Ссылка сброса: {'ВИДНА' if reset_link_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"🍪 Баннер согласия: {'ПРИСУТСТВУЕТ' if cookie_banner_locator.count() > 0 else 'ОТСУТСТВУЕТ'}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")