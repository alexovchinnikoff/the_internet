# tests/ui/test_wysiwyg_ed_integration.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPage, WysiwygEdPageElms


@allure.feature("WYSIWYG Editor — Интеграционное тестирование")
@allure.story("Проверка комплексной работы редактора")
@allure.title("Тест: Интеграционное тестирование WYSIWYG редактора")
@allure.description(
    "Проверяет комплексную работу редактора TinyMCE в реальных сценариях:\n"
    "1. Создание и редактирование контента.\n"
    "2. Применение форматирования.\n"
    "3. Вставка медиафайлов.\n"
    "4. Переключение режимов.\n"
    "5. Сохранение состояния.\n"
    "6. Обработка ошибок.\n\n"
    "Тест имитирует работу реального пользователя и проверяет стабильность редактора."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_integration(page: Page):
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
        editor_frame = page.frame_locator(elms.EDITOR_IFRAME).first

    # --- Шаг 4: Базовые проверки (URL, заголовок, iframe) ---
    with allure.step("Базовые проверки URL и видимости элементов"):
        assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert iframe_locator.count() == 1, "iframe редактора не найден"
        assert iframe_locator.is_visible(), "iframe редактора не виден"
        assert textarea_locator.count() == 1, "Исходный textarea не найден в DOM"

    # --- Шаг 5: Ожидание полной инициализации редактора ---
    with allure.step("Ожидание полной инициализации TinyMCE редактора"):
        page.wait_for_timeout(3000)
        is_initialized = page.evaluate("""() => {
            return typeof tinymce !== 'undefined' && tinymce.activeEditor !== null;
        }""")
        assert is_initialized, "Редактор TinyMCE не инициализирован"

    # --- Шаг 6: Создание и форматирование контента ---
    with allure.step("Создание и форматирование контента"):
        test_content = "Заголовок статьи\n\nЭтот текст будет отформатирован.\n\nСписок:\n- Пункт 1\n- Пункт 2\n- Пункт 3\n\nСсылка: https://example.com"

        editor_frame.evaluate(f"""() => {{
            const editor = tinymce.activeEditor;
            editor.setContent('{test_content}');
        }}""")
        page.wait_for_timeout(500)

        # Применяем форматирование: жирный текст, список, ссылка
        editor_frame.locator("button[aria-label*='Bold']").click()
        editor_frame.keyboard.press("ArrowDown")
        editor_frame.keyboard.press("Enter")
        editor_frame.locator("button[aria-label*='Bullet']").click()
        editor_frame.locator("button[aria-label*='Link']").click()

        content = editor_frame.evaluate("() => tinymce.activeEditor.getContent()")
        assert "bold" in content.lower(), "Жирное форматирование не применено"
        assert "<ul>" in content, "Нумерованный список не создан"
        assert "href" in content, "Ссылка не вставлена"

    # --- Шаг 7: Вставка медиафайлов ---
    with allure.step("Вставка медиафайлов"):
        image_url = "https://via.placeholder.com/150"
        editor_frame.evaluate(f"""() => {{
            const editor = tinymce.activeEditor;
            editor.setContent(editor.getContent() + `<img src="${image_url}" alt="Test Image">`);
        }}""")
        page.wait_for_timeout(500)

        content = editor_frame.evaluate("() => tinymce.activeEditor.getContent()")
        assert image_url in content, "Изображение не вставлено"

    # --- Шаг 8: Переключение между режимами ---
    with allure.step("Переключение между режимами (Visual ↔ Source)"):
        source_button = editor_frame.locator("button[aria-label*='Source']")
        source_button.click()
        page.wait_for_timeout(800)

        source_textarea = editor_frame.locator("textarea.tox-source-area")
        assert source_textarea.is_visible(), "Режим Source Code не активирован"

        source_button.click()  # Возвращаемся в Visual
        page.wait_for_timeout(800)

        assert not source_textarea.is_visible(), "Поле исходного кода всё ещё видно"

    # --- Шаг 9: Проверка сохранения состояния ---
    with allure.step("Проверка сохранения состояния"):
        final_content = editor_frame.evaluate("() => tinymce.activeEditor.getContent({ format: 'text' })")
        expected_parts = [
            "Заголовок статьи",
            "Этот текст будет отформатирован",
            "Список:",
            "Пункт 1",
            "Пункт 2",
            "Пункт 3",
            "Ссылка: https://example.com",
            "Test Image"
        ]

        for part in expected_parts:
            assert part in final_content, f"Часть контента '{part}' не сохранена"

    # --- Шаг 10: Обработка ошибок ---
    with allure.step("Обработка ошибок: некорректный ввод"):
        malformed_html = "<div><p>Некорректный тег"
        editor_frame.evaluate(f"""() => {{
            const editor = tinymce.activeEditor;
            editor.setContent('{malformed_html}');
        }}""")
        page.wait_for_timeout(500)

        content = editor_frame.evaluate("() => tinymce.activeEditor.getContent()")
        assert malformed_html not in content, "Редактор сохранил некорректный HTML"

    # --- Шаг 11: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов интеграционного тестирования"):
        allure.attach(
            "✓ Контент создан и отформатирован корректно\n"
            "✓ Медиафайлы вставлены\n"
            "✓ Режимы переключения работают\n"
            "✓ Состояние сохраняется\n"
            "✓ Ошибки обрабатываются корректно\n"
            "⚠️ Тест подтвердил стабильность редактора в реальных сценариях.",
            name="Итог интеграционного тестирования WYSIWYG Editor",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 12: Создание скриншота ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "wysiwyg_ed_integration.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="WYSIWYG Editor Integration Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 13: Финальная фиксация успеха ---
    with allure.step("Тест завершён успешно: все интеграционные проверки пройдены"):
        allure.attach(
            "Все интеграционные проверки пройдены.\n"
            "Редактор стабильно работает в реальных сценариях использования.",
            name="Статус интеграционного теста",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    if not os.environ.get('CI'):
        print(f"\n✅ Интеграционный тест WYSIWYG успешно пройден")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📸 Скриншот сохранён: {screenshot_path}")
        print("✅ Все интеграционные проверки пройдены")
