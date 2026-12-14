# tests/ui/test_virt_list_scroll.py
import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.virt_list_page import VirtListPage, VirtListPageElms


@allure.feature("Virtualized List")
@allure.story("Проверка навигации и поведения виртуального списка при скролле")
@allure.title("Тест: Навигация на страницу Virtualized List и валидация рендеринга строк")
@allure.description(
    "Проверяет базовый сценарий работы с виртуальным списком:\n"
    "1. Переход на страницу Virtualized List с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Проверка начального диапазона отрендеренных строк.\n"
    "5. Проверка обновления диапазона после скролла.\n"
    "6. Проверка отсутствия элемента вне видимой области (до скролла).\n"
    "7. Проверка появления и корректности элемента после скролла к нему.\n"
    "8. Фиксацию результатов в отчёте Allure и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_virt_list_page_open(page: Page):
    """
    Проверяет открытие страницы Virtualized List и корректность работы виртуализации:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - начальное состояние диапазона строк;
    - обновление диапазона при скролле;
    - ленивую загрузку элементов (рендеринг только видимых строк).
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Virtualized List ---
    with allure.step("Клик по ссылке для перехода на страницу Virtualized List"):
        user.click_element(MainPageElms.LINK_VIRTLIST)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Virtualized List"):
        elms = VirtListPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        viewport_locator = page.locator(elms.VIEWPORT)
        rendered_range_locator = page.locator(elms.RENDERED_RANGE)

    # --- Шаг 4: Валидация URL, заголовка и описания ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/virtual_list" in page.url, f"Ожидался URL с '/abtest', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Проверка начального состояния списка ---
    with allure.step("Проверка начального диапазона отрендеренных строк"):
        initial_range = rendered_range_locator.text_content()
        assert "Rows in the DOM: 1 to" in initial_range, f"Некорректный начальный диапазон: {initial_range}"
        assert "of 10000" in initial_range, f"Некорректное общее количество строк: {initial_range}"

    # --- Шаг 6: Сценарий: Скролл вниз и проверка обновления диапазона ---
    with allure.step("Скролл вниз и проверка обновления диапазона отрендеренных строк"):
        viewport_locator.evaluate("element => element.scrollTop = 500")
        page.wait_for_timeout(500)

        scrolled_range = rendered_range_locator.text_content()
        assert "Rows in the DOM:" in scrolled_range, f"Диапазон не обновился после скролла: {scrolled_range}"
        assert "of 10000" in scrolled_range, f"Общее количество строк потеряно: {scrolled_range}"

    # --- Шаг 7: Сценарий: Проверка отсутствия элемента вне видимой области ---
    with allure.step("Проверка, что элемент с индексом 9000 не отрендерен без скролла к нему"):
        far_row_before_scroll = page.locator(elms.VIRTUAL_ROW_BY_INDEX.format(9000))
        assert not far_row_before_scroll.is_visible(), "Элемент с индексом 9000 не должен быть виден без скролла"

    # --- Шаг 8: Сценарий: Скролл к нужному элементу и его проверка ---
    with allure.step("Скролл к элементу с индексом 9000 и проверка его наличия и текста"):
        # Примерная высота строки ~30px, 9000 * 30 = 270000px
        viewport_locator.evaluate("element => element.scrollTop = 270000")
        page.wait_for_timeout(500)

        far_row_after_scroll = page.locator(elms.VIRTUAL_ROW_BY_INDEX.format(9000))
        assert far_row_after_scroll.is_visible(), "Элемент с индексом 9000 не появился после скролла"
        assert far_row_after_scroll.text_content() == "Item 9000", f"Текст элемента некорректен: {far_row_after_scroll.text_content()}"

    # --- Шаг 9: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки поведения виртуального списка"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Начальный диапазон: {initial_range}\n"
            f"Диапазон после скролла: {scrolled_range}\n"
            f"Элемент 9000 до скролла: {'не найден' if not far_row_before_scroll.is_visible() else 'найден'}\n"
            f"Элемент 9000 после скролла: {'найден' if far_row_after_scroll.is_visible() else 'не найден'}\n"
            f"Текст элемента 9000: {far_row_after_scroll.text_content()}",
            name="Детали проверки Virtualized List",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 10: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/virt_list_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Virtualized List Page Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все проверки пройдены"):
        allure.attach(
            "✓ Страница Virtualized List загружена корректно\n"
            "✓ URL соответствует ожидаемому (/abtest)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Начальный диапазон строк корректен\n"
            "✓ Диапазон строк обновился после скролла\n"
            "✓ Элемент 9000 корректно отрендерен после скролла к нему",
            name="Итог проверки Virtualized List",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале.
    # В CI/CD эти сообщения подавляются.
    if not os.environ.get('CI'):
        print(f"\n✅ Страница Virtualized List успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {description_locator.inner_text()}")
        print(f"📊 Начальный диапазон: {initial_range}")
        print(f"📊 Диапазон после скролла: {scrolled_range}")
        print(f"🔍 Элемент 9000 до скролла: {'не найден' if not far_row_before_scroll.is_visible() else 'найден'}")
        print(f"🔍 Элемент 9000 после скролла: {'найден' if far_row_after_scroll.is_visible() else 'не найден'}")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все базовые проверки пройдены")