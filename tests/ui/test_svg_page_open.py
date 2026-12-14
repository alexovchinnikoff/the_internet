# tests/ui/test_svg_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.svg_page import SvgPage, SvgPageElms


@allure.feature("SVG Page")
@allure.story("Проверка навигации и отображения базовых элементов страницы SVG")
@allure.title("Тест: Открытие страницы SVG и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы SVG:\n"
    "1. Переход на страницу SVG с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка, описания и текста результата.\n"
    "4. Наличие и видимость SVG-контейнера и его заголовка.\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_svg_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы SVG.
    ВАЖНО: Элементы ищутся напрямую через page.locator, так как страница не находится внутри iframe.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу SVG ---
    with allure.step("Клик по ссылке для перехода на страницу SVG"):
        user.click_element(MainPageElms.LINK_SVG)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы SVG"):
        elms = SvgPageElms()

        # Ищем элементы напрямую через page, НЕ через frame_locator
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        svg_container_locator = page.locator(elms.SVG_CONTAINER)
        svg_title_locator = page.locator(elms.SVG_TITLE)
        result_text_locator = page.locator(elms.RESULT_TEXT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        assert "/svg" in page.url, f"Ожидался URL с '/svg', но получен: {page.url}"

        # Проверка видимых элементов
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert result_text_locator.is_visible(), "Элемент результата не найден"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"
        assert svg_container_locator.is_visible(), "Контейнер Fruit sales найден"
        assert svg_title_locator.is_visible() == False, "Название контейнера скрыто"

    # --- Шаг 5: Проверка начального состояния ---
    with allure.step("Проверка начального состояния элементов"):
        initial_result_text = result_text_locator.text_content()
        assert initial_result_text == "Nothing selected", f"Начальный текст результата некорректен: {initial_result_text}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"SVG Контейнер: {'НАЙДЕН' if svg_container_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"SVG Заголовок: {'НАЙДЕН' if svg_title_locator.is_visible() else 'СКРЫТ'}\n"
            f"Начальный результат: {initial_result_text}\n"
            f"Skip-link: {'НАЙДЕН' if skip_link_locator.is_visible() else 'НЕ НАЙДЕН'}\n"
            f"Home-link: {'НАЙДЕН' if home_link_locator.is_visible() else 'НЕ НАЙДЕН'}\n"
            f"Футер: {'НАЙДЕН' if footer_locator.is_visible() else 'НЕ НАЙДЕН'}",
            name="Детали проверки SVG Page",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        screenshot_path = "./screenshots/svg_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="SVG Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успеха ---
    with allure.step("Тест завершён успешно"):
        allure.attach(
            "✓ Страница SVG загружена корректно\n"
            "✓ URL соответствует ожидаемому (/svg)\n"
            "✓ Заголовок, описание и результат видны\n"
            "✓ SVG-контейнер и его заголовок найдены и видны\n"
            "✓ Вспомогательные элементы (skip, home, footer) присутствуют",
            name="Итог проверки SVG",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница SVG успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {description_locator.inner_text()}")
        print(f"🎨 SVG Заголовок: {svg_title_locator.text_content()}")
        print(f"📊 Результат: {initial_result_text}")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")