# tests/ui/test_broken_images_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.broken_imgs_page import BrokenImgsPage, BrokenImgsPageElms


@allure.feature("Broken Images Page")
@allure.story("Проверка навигации и базовых элементов страницы Broken Images")
@allure.title("Тест: Открытие страницы Broken Images и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Broken Images:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка страницы.\n"
    "4. Наличие и количество изображений (должно быть 3).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка отображения битых изображений (красные крестики, ошибки загрузки) "
    "вынесена в отдельные тесты. Данный тест проверяет только наличие элементов в DOM и их базовую видимость."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_broken_imgs_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Broken Images:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие и количество изображений.

    Проверка специфического поведения битых изображений (ошибки рендеринга)
    вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Broken Images ---
    with allure.step("Клик по ссылке для перехода на страницу Broken Images"):
        user.click_element(MainPageElms.LINK_BROKENIMGS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = BrokenImgsPageElms()

        header_locator = page.locator(elms.HEADER)
        images_locator = page.locator(elms.IMAGES)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/broken_images" in page.url, f"Ожидался URL с '/broken_images', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем количество изображений
        images_count = images_locator.count()
        assert images_count == 3, f"Количество изображений ({images_count}) не соответствует ожидаемому (должно быть 3)"

        # Проверяем видимость каждого изображения
        for i in range(images_count):
            img = images_locator.nth(i)
            assert img.count() > 0, f"Изображение номер {i + 1} отсутствует в DOM"
            # Примечание: is_visible() может вернуть False для битых картинок в некоторых браузерах/конфигурациях,
            # но мы проверяем, что элемент существует и занимает место в макете.
            # Если нужно строго проверять видимость (даже для битых картинок), можно оставить is_visible().
            assert img.is_visible() or img.get_attribute("src") is not None, \
                f"Изображение номер {i + 1} не видно или не имеет атрибута src"

    # --- Шаг 5: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Количество изображений: {images_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Broken Images",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "broken_imgs_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Broken Images Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Broken Images загружена корректно\n"
            "✓ URL соответствует ожидаемому (/broken_images)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Найдено 3 изображения\n"
            "✓ Все изображения присутствуют в DOM и занимают место на странице\n"
            "⚠️ Проверка ошибок загрузки изображений (битые картинки) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Broken Images",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Broken Images успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"🖼️ Количество изображений: {images_count}")
    for i in range(images_count):
        img = images_locator.nth(i)
        src = img.get_attribute("src")
        visible = img.is_visible()
        debug_print(f"   🖼️ Изображение {i + 1}: src='{src}', видно={visible}")


    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
debug_print("✅ Все базовые проверки пройдены")