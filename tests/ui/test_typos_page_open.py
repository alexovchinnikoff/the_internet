# tests/ui/test_typos_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.typos_page import TyposPage, TyposPageElms


@allure.feature("Typos Page")
@allure.story("Проверка базовой навигации и отображения контента страницы Typos")
@allure.title("Тест: Открытие страницы Typos и валидация базовых элементов")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Typos:\n"
    "1. Переход на страницу Typos с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Наличие вспомогательных элементов (skip-link, home-link, footer).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка случайного появления опечаток вынесена в отдельный тест."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_typos_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Typos:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL.

    Проверка случайного появления опечаток (A/B‑логика) вынесена в отдельный тест.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Typos ---
    with allure.step("Клик по ссылке для перехода на страницу Typos"):
        user.click_element(MainPageElms.LINK_TYPOS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Typos"):
        elms = TyposPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/typos" in page.url, f"Ожидался URL с '/typos', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Статус skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Статус home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Статус футера: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки базовых элементов Typos Page",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        screenshot_path = "./screenshots/typos_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Typos Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Typos загружена корректно\n"
            "✓ URL соответствует ожидаемому (/typos)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) присутствуют",
            name="Итог проверки открытия страницы Typos",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Typos успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()}")
    debug_print(f"🔗 Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}")
    debug_print(f"🏠 Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}")
    debug_print(f"⛶ Футер: {'найден' if footer_locator.is_visible() else 'не найден'}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")