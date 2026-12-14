# tests/ui/test_virt_list_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.virt_list_page import VirtListPage, VirtListPageElms


@allure.feature("Virtualized List")
@allure.story("Проверка навигации и отображения базовых элементов страницы")
@allure.title("Тест: Открытие страницы Virtualized List и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Virtualized List:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Наличие ключевых контейнеров (viewport, spacer) и индикатора диапазона.\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_virt_list_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Virtualized List:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL.
    Скролл и проверка рендеринга строк вынесены в отдельный тест.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Virtualized List ---
    with allure.step("Клик по ссылке для перехода на страницу Virtualized List"):
        user.click_element(MainPageElms.LINK_VIRTLIST)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Virtualized List"):
        elms = VirtListPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        viewport_locator = page.locator(elms.VIEWPORT)
        spacer_locator = page.locator(elms.SPACER)
        rendered_range_locator = page.locator(elms.RENDERED_RANGE)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/virtual_list" in page.url, f"Ожидался URL с '/abtest', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert viewport_locator.is_visible(), "Контейнер списка (viewport) не найден"
        assert spacer_locator.is_visible(), "Элемент spacer не найден"
        assert rendered_range_locator.is_visible(), "Индикатор диапазона отрендеренных строк не найден"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Статус viewport: {'найден' if viewport_locator.is_visible() else 'не найден'}\n"
            f"Статус spacer: {'найден' if spacer_locator.is_visible() else 'не найден'}\n"
            f"Текущий диапазон строк: {rendered_range_locator.text_content()}",
            name="Детали проверки базовых элементов Virtualized List",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        screenshot_path = "./screenshots/virt_list_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Virtualized List Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Virtualized List загружена корректно\n"
            "✓ URL соответствует ожидаемому (/abtest)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Ключевые контейнеры (viewport, spacer) присутствуют\n"
            "✓ Индикатор диапазона строк отображается",
            name="Итог проверки открытия страницы Virtualized List",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Virtualized List успешно открыта")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()}")
    debug_print(f"📊 Текущий диапазон строк: {rendered_range_locator.text_content()}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")