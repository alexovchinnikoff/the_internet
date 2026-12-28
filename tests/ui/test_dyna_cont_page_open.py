# tests/ui/test_dyna_cont_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_cont_page import DynaContPageElms


@allure.feature("Dynamic Content Page")
@allure.story("Проверка навигации и базовых элементов страницы Dynamic Content")
@allure.title("Тест: Открытие страницы Dynamic Content и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Dynamic Content:\n"
    "1. Переход на страницу Dynamic Content с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка, описания и ключевых элементов.\n"
    "4. Наличие и видимость кнопки 'Make it static'.\n"
    "5. Количество изображений и текстовых блоков.\n"
    "6. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка динамического обновления контента (клики, смена текста) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dyna_cont_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Dynamic Content:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - количество изображений и текстовых блоков.

    Проверка динамического поведения (обновление контента при клике) вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Dynamic Content ---
    with allure.step("Клик по ссылке для перехода на страницу Dynamic Content"):
        user.click_element(MainPageElms.LINK_DYNACONT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Dynamic Content"):
        elms = DynaContPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        make_static_locator = page.locator(elms.MAKE_STATIC)
        page_images_locator = page.locator(elms.PAGE_IMAGES)
        text_container_locator = page.locator(elms.TEXT)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/dynamic_content" in page.url, f"Ожидался URL с '/dynamic_content', но получен: {page.url}"

        # Проверяем видимость основных элементов
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert make_static_locator.is_visible(), "Кнопка 'Make it static' не видна"

        # Проверяем количество изображений
        image_count = page_images_locator.count()
        assert image_count >= 3, f"Найдено изображений: {image_count}. Ожидалось минимум 3."

        # Проверяем текстовые блоки
        text_count = text_container_locator.count()
        assert text_count >= 3, f"Найдено текстовых блоков: {text_count}. Ожидалось минимум 3."

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()[:100]}...\n"
            f"Кнопка 'Make it static': {'ВИДНА' if make_static_locator.is_visible() else 'НЕ ВИДНА'}\n"
            f"Количество изображений: {image_count}\n"
            f"Количество текстовых блоков: {text_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Dynamic Content",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"dyna_cont_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Dynamic Content Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Dynamic Content загружена корректно\n"
            "✓ URL соответствует ожидаемому (/dynamic_content)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Кнопка 'Make it static' видна\n"
            "✓ Найдено минимум 3 изображения\n"
            "✓ Найдено минимум 3 текстовых блока\n"
            "⚠️ Проверка динамического обновления контента вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Dynamic Content",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Dynamic Content успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"🖱️ Кнопка 'Make it static': {'ВИДНА' if make_static_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📷 Количество изображений: {image_count}")
    debug_print(f"📖 Количество текстовых блоков: {text_count}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")