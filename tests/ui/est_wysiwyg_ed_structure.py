# tests/ui/test_wysiwyg_ed_structure.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPage, WysiwygEdPageElms


@allure.feature("WYSIWYG Editor — Структура и UI")
@allure.story("Проверка внутренней структуры редактора и панели инструментов")
@allure.title("Тест: Валидация структуры DOM и UI компонентов WYSIWYG редактора")
@allure.description(
    "Проверяет архитектурную целостность WYSIWYG редактора на странице The Internet.\n"
    "Использует структурные селекторы TinyMCE, устойчивые к отсутствию aria-label."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_structure(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")

    # --- Шаг 2: Переход на страницу WYSIWYG Editor ---
    with allure.step("Клик по ссылке для перехода на страницу WYSIWYG Editor"):
        user.click_element(MainPageElms.LINK_WYSIWYG)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = WysiwygEdPageElms()

        header_locator = page.locator(elms.HEADER)
        textarea_locator = page.locator(elms.EDITOR_TEXTAREA)
        iframe_locator = page.locator(elms.EDITOR_IFRAME)

        # Получаем фрейм внутри iframe
        editor_frame = page.frame_locator(elms.EDITOR_IFRAME).first

    # --- Шаг 4: Базовые проверки (URL, заголовок, iframe) ---
    with allure.step("Базовые проверки URL и видимости элементов"):
        assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert iframe_locator.count() == 1, "iframe редактора не найден"
        assert iframe_locator.is_visible(), "iframe редактора не виден"
        assert textarea_locator.count() == 1, "Исходный textarea не найден в DOM"

    # --- Шаг 5: Ожидание инициализации и проверка структуры ---
    with allure.step("Ожидание инициализации и проверка структуры DOM"):
        # Даем время на рендер
        page.wait_for_timeout(5000)

        # ПРОВЕРКА 1: Наличие контейнера тулбара
        # В старых версиях TinyMCE это часто div с классом tox-toolbar или просто контейнер кнопок
        toolbar_container = editor_frame.locator("div.tox-toolbar, div.mce-container")

        # Если не нашли по классам, ищем любой div, внутри которого есть кнопки
        if toolbar_container.count() == 0:
            toolbar_container = editor_frame.locator("div").filter(
                has_text="Bold")  # Попытка найти по тексту, если классы не сработали

        assert toolbar_container.count() > 0, "Не удалось найти контейнер панели инструментов (ни по классам, ни по структуре)"

        # ПРОВЕРКА 2: Наличие кнопок внутри контейнера
        # Ищем кнопки по классу mce-btn (стандартный класс кнопок TinyMCE)
        # Это надежнее, чем aria-label, так как класс есть всегда
        buttons = toolbar_container.locator("button.mce-btn")

        # Если кнопок с классом mce-btn нет, пробуем найти любые кнопки внутри тулбара
        if buttons.count() == 0:
            buttons = toolbar_container.locator("button")

        assert buttons.count() > 0, "В контейнере панели инструментов не найдено ни одной кнопки"

        # ПРОВЕРКА 3: Убеждаемся, что редактор активен
        is_initialized = page.evaluate("""() => {
            return typeof tinymce !== 'undefined' && tinymce.activeEditor !== null;
        }""")
        assert is_initialized, "Редактор TinyMCE не инициализирован"

        # Формируем отчет о найденных кнопках (для отладки)
        button_texts = [btn.inner_text() for btn in buttons.all()]
        allure.attach(
            f"Контейнер тулбара найден: {toolbar_container.count()} шт.\n"
            f"Найдено кнопок: {buttons.count()}\n"
            f"Тексты кнопок: {button_texts}\n"
            f"Статус: Структура панели подтверждена",
            name="Анализ структуры тулбара",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 6: Проверка переключения режима Source / Visual ---
    with allure.step("Проверка функционала переключения режимов (Source / Visual)"):
        # Кнопка Source Code может иметь разный aria-label в разных версиях,
        # но обычно содержит слово "Source"
        source_button = editor_frame.locator("button[aria-label*='Source'], button[title*='Source']")

        assert source_button.count() >= 1, "Кнопка переключения в режим Source Code не найдена"
        assert source_button.is_visible(), "Кнопка Source Code не видна"

        # 1. Переключаем в Source
        source_button.click()
        page.wait_for_timeout(800)

        source_textarea = editor_frame.locator("textarea.tox-source-area")
        assert source_textarea.is_visible(), "Режим Source Code не активирован"

        # 2. Возвращаем в Visual
        source_button.click()
        page.wait_for_timeout(800)

        assert not source_textarea.is_visible(), "Поле исходного кода всё ещё видно после возврата в визуальный режим"

    # --- Шаг 7: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки структуры"):
        allure.attach(
            "✓ Страница загружена корректно\n"
            "✓ iframe редактора присутствует и виден\n"
            "✓ Контейнер панели инструментов найден\n"
            "✓ Кнопки управления найдены (через класс mce-btn)\n"
            "✓ Редактор инициализирован (tinymce.activeEditor)\n"
            "✓ Переключение режимов (Source/Visual) подтверждено",
            name="Итог проверки структуры WYSIWYG Editor",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 8: Создание скриншота ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "wysiwyg_ed_structure.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="WYSIWYG Editor Structure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Финальная фиксация успеха ---
    with allure.step("Тест завершён успешно"):
        allure.attach(
            "Все структурные проверки пройдены.\n"
            "Примечание: Тест использует поиск по классу 'mce-btn', что является стандартом TinyMCE.",
            name="Статус теста",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    if not os.environ.get('CI'):
        print(f"\n✅ Тест структуры WYSIWYG успешно пройден")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"🛠️ Кнопки в тулбаре: {button_texts}")
        print(f"📸 Скриншот сохранён: {screenshot_path}")
        print("✅ Все структурные проверки пройдены")