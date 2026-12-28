# tests/ui/test_disapp_elms_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms

@allure.feature("Disappearing Elements Page")
@allure.story("Проверка навигации и базовых элементов страницы Disappearing Elements")
@allure.title("Тест: Открытие страницы Disappearing Elements и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Disappearing Elements:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и основного текста.\n"
    "4. Наличие и видимость навигационных ссылок.\n"
    "5. Соответствие количества ссылок ожидаемому диапазону (4 или 5).\n"
    "6. Фиксацию результатов и скриншот.\n\n"
    "Примечание: проверка исчезновения элементов вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_disapp_elms_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Disappearing Elements:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие и видимость навигационных ссылок.

    Проверка динамического исчезновения элементов вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Disappearing Elements ---
    with allure.step("Клик по ссылке для перехода на страницу Disappearing Elements"):
        user.click_element(MainPageElms.LINK_DISAPPELMS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = DisAppElmsPageElms()

        header_locator = page.locator(elms.HEADER)
        text_locator = page.locator(elms.DESCRIPTION)  # Исправленный локатор

        # Навигационные ссылки
        home_link_locator = page.locator(elms.NAV_LINK_HOME)
        about_link_locator = page.locator(elms.NAV_LINK_ABOUT)
        contact_link_locator = page.locator(elms.NAV_LINK_CONTACT)
        portfolio_link_locator = page.locator(elms.NAV_LINK_PORTFOLIO)
        gallery_link_locator = page.locator(elms.NAV_LINK_GALLERY)

        # Группа всех ссылок для подсчёта
        links_all_locator = page.locator(elms.NAV_LINKS_ALL)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/disappearing_elements" in page.url, f"Ожидался URL с '/disappearing_elements', но получен: {page.url}"

        # Проверяем видимость заголовка
        assert header_locator.is_visible(), "Заголовок страницы не отображается"

        # Проверяем видимость основного текста (исправленный локатор)
        assert text_locator.is_visible(), "Основной текст страницы отсутствует"

        # Проверяем видимость навигационных ссылок
        assert home_link_locator.is_visible(), "Ссылка 'Home' не видна"
        assert about_link_locator.is_visible(), "Ссылка 'About' не видна"
        assert contact_link_locator.is_visible(), "Ссылка 'Contact' не видна"
        assert portfolio_link_locator.is_visible(), "Ссылка 'Portfolio' не видна"
        # assert gallery_link_locator.is_visible(), "Ссылка 'Portfolio' не видна"

        # Проверяем количество ссылок в меню
        links_count = links_all_locator.count()
        assert links_count in (4, 5), f"Количество ссылок ({links_count}) не соответствует ожидаемому диапазону (4 или 5)"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Основной текст: {'ВИДЕН' if text_locator.is_visible() else 'НЕ ВИДЕН'}\n"
            f"Ссылка 'Home': {'ВИДНА' if home_link_locator.is_visible() else 'НЕ ВИДНА'}\n"
            f"Ссылка 'About': {'ВИДНА' if about_link_locator.is_visible() else 'НЕ ВИДНА'}\n"
            f"Ссылка 'Contact': {'ВИДНА' if contact_link_locator.is_visible() else 'НЕ ВИДНА'}\n"
            f"Ссылка 'Portfolio': {'ВИДНА' if portfolio_link_locator.is_visible() else 'НЕ ВИДНА'}\n"
            f"Количество ссылок в меню: {links_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Disappearing Elements",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"disapp_elms_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Disappearing Elements Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Disappearing Elements загружена корректно\n"
            "✓ URL соответствует ожидаемому (/disappearing_elements)\n"
            "✓ Заголовок и основной текст видны\n"
            "✓ Навигационные ссылки ('Home', 'About', 'Contact', 'Portfolio') видны\n"
            "✓ Количество ссылок соответствует ожидаемому (4 или 5)\n"
            "⚠️ Проверка исчезновения элементов вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Disappearing Elements",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Disappearing Elements успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📖 Основной текст: {'ВИДЕН' if text_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"🏠 Ссылка 'Home': {'ВИДНА' if home_link_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"ℹ️ Ссылка 'About': {'ВИДНА' if about_link_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📞 Ссылка 'Contact': {'ВИДНА' if contact_link_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"🎨 Ссылка 'Portfolio': {'ВИДНА' if portfolio_link_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"⚙️ Количество ссылок в меню: {links_count}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")