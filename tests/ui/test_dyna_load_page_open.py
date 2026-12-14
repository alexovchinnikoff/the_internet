# tests/ui/test_dyna_cont_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_load_page import DynaLoadPageElms, DynaLoadPage


@allure.feature("Dynamic Loading Page")
@allure.story("Проверка навигации и базовых элементов страницы Dynamic Loading")
@allure.title("Тест: Открытие страницы Dynamic Loading и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Dynamic Loading:\n"
    "1. Переход на страницу Dynamic Loading с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Наличие ссылок на примеры (Example 1 и Example 2).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка взаимодействия с кнопками (рендер элементов, индикаторы загрузки) "
    "вынесена в отдельные тесты для каждого примера."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dyna_load_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Dynamic Loading:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL.

    Проверка сценариев с кликами, ожиданием загрузки и рендером элементов
    вынесена в отдельные тесты (например, test_dyna_load_example_1.py, test_dyna_load_example_2.py).
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Dynamic Loading ---
    with allure.step("Клик по ссылке для перехода на страницу Dynamic Loading"):
        user.click_element(MainPageElms.LINK_DYNALOAD)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Dynamic Loading"):
        elms = DynaLoadPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        link_ex1_locator = page.locator(elms.LINK_EXAMPLE_1)
        link_ex2_locator = page.locator(elms.LINK_EXAMPLE_2)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем, что URL соответствует ожидаемому (не /abtest, а /dynamic_loading)
        assert "/dynamic_loading" in page.url, f"Ожидался URL с '/dynamic_loading', но получен: {page.url}"

        # Проверяем видимость базовых элементов, которые пользователь видит сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert link_ex1_locator.is_visible(), "Ссылка на Example 1 не видна"
        assert link_ex2_locator.is_visible(), "Ссылка на Example 2 не видна"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Проверка структуры ссылок на примеры ---
    with allure.step("Проверка ссылок на примеры"):
        # Проверяем, что ссылки ведут на соответствующие страницы
        href_ex1 = link_ex1_locator.get_attribute("href")
        href_ex2 = link_ex2_locator.get_attribute("href")

        assert href_ex1 is not None, "Ссылка Example 1 не имеет атрибута href"
        assert href_ex2 is not None, "Ссылка Example 2 не имеет атрибута href"

        # Проверяем, что ссылки содержат ожидаемые части URL
        assert "/dynamic_loading/1" in href_ex1, f"Неверный URL для Example 1: {href_ex1}"
        assert "/dynamic_loading/2" in href_ex2, f"Неверный URL для Example 2: {href_ex2}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Ссылка Example 1: {href_ex1}\n"
            f"Ссылка Example 2: {href_ex2}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки базовых элементов Dynamic Loading",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/dyna_load_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Dynamic Loading Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Dynamic Loading загружена корректно\n"
            "✓ URL соответствует ожидаемому (/dynamic_loading)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Ссылки на Example 1 и Example 2 присутствуют и ведут на правильные страницы\n"
            "✓ Футер страницы найден\n"
            "⚠️ Проверка взаимодействия с кнопками (рендер элементов, загрузка) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Dynamic Loading",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Dynamic Loading успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"🔗 Ссылка Example 1: {href_ex1}")
    debug_print(f"🔗 Ссылка Example 2: {href_ex2}")
    debug_print(f"⛰️ Футер: {'ВИДЕН' if footer_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")