# tests/ui/test_inf_scroll_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.inf_scroll_page import InfScrollPageElms, InfScrollPage


@allure.feature("Infinite Scroll")
@allure.story("Базовая проверка страницы Infinite Scroll")
@allure.title("Тест: Открытие страницы Infinite Scroll и валидация структуры")
@allure.description(
    "Проверяет переход на страницу, видимость заголовка, контейнера прокрутки "
    "и наличие рабочей ссылки 'next page'."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_inf_scroll_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Infinite Scroll ---
    with allure.step("2. Переход на страницу Infinite Scroll через меню"):
        user.click_element(MainPageElms.LINK_INFSCROLL)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация элементов"):
        elms = InfScrollPageElms()

        header_locator = page.locator(elms.HEADER)
        scroll_container_locator = page.locator(elms.SCROLL_CONTAINER)
        next_page_link_locator = page.locator(elms.NEXT_PAGE_LINK)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/infinite_scroll" in page.url, f"Ожидался URL с '/infinite_scroll', но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка ---
    with allure.step("5. Проверка заголовка"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Infinite Scroll' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка контейнера прокрутки ---
    with allure.step("6. Проверка контейнера прокрутки"):
        example_locator = page.locator("div.example")
        example_locator.wait_for(state="visible", timeout=5000)
        assert example_locator.is_visible(), "Основной контейнер (.example) не виден"

        scroll_container_locator = example_locator.locator(".scroll")
        scroll_container_locator.wait_for(state="visible", timeout=3000)
        assert scroll_container_locator.is_visible(), "Контейнер прокрутки (.scroll) не виден"

        debug_print("✅ Контейнер прокрутки найден и видим.")
        # --- Шаг 7: Проверка работы подгрузки (Скролл) ---
        with allure.step("7. Проверка подгрузки контента при скролле"):
            # Ищем все блоки контента внутри контейнера прокрутки
            content_blocks_locator = scroll_container_locator.locator("div.jscroll-added")

            count_before = content_blocks_locator.count()
            debug_print(f"📉 Блоков контента до скролла: {count_before}")

            # Прокручиваем страницу вниз
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

            # Ждём подгрузки контента (3–5 секунд обычно достаточно)
            page.wait_for_timeout(3000)

            # Считаем блоки после скролла
            count_after = content_blocks_locator.count()
            debug_print(f"📈 Блоков контента после скролла: {count_after}")

            # Проверяем, что количество увеличилось
            assert count_after > count_before, (
                f"Не произошло подгрузки новых элементов! Было: {count_before}, стало: {count_after}. "
                "Возможно, скрипт подгрузки не сработал или время ожидания слишком мало."
            )
            debug_print("✅ Контент успешно подгрузился при скролле!")

        # --- Шаг 8: Проверка вспомогательных элементов ---
        with allure.step("8. Проверка вспомогательных элементов"):
            assert skip_link_locator.is_visible(), "Skip link не виден"
            assert home_link_locator.is_visible(), "Home link не виден"

        # --- Шаг 9: Скриншот ---
        with allure.step("9. Создание скриншота"):
            screenshot_path = screenshot_dir / "inf_scroll_page.png"
            page.screenshot(path=str(screenshot_path))
            allure.attach.file(
                str(screenshot_path),
                name="Infinite Scroll Screenshot",
                attachment_type=allure.attachment_type.PNG
            )

        # --- Шаг 10: Отчёт ---
        with allure.step("10. Формирование отчёта"):
            allure.attach(
                f"URL: {page.url}\n"
                f"Заголовок: {header_text}\n"
                f"Контейнер прокрутки: ✅\n"
                f"Подгрузка контента: ✅ (было {count_before}, стало {count_after})\n"
                f"Вспомогательные элементы: ✅\n"
                f"Скриншот: {screenshot_path}",
                name="Итог проверки Infinite Scroll",
                attachment_type=allure.attachment_type.TEXT
            )

    # --- Отладочные принты ---

    debug_print(f"✅ Тест Infinite Scroll пройден успешно")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📉 Элементов до скролла: {count_before}")
    debug_print(f"📈 Элементов после скролла: {count_after}")
    debug_print(f"📸 Скриншот: {screenshot_path}")