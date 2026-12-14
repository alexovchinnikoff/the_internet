# tests/ui/test_wysiwyg_ed_text_format.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPage, WysiwygEdPageElms


@allure.feature("WYSIWYG Editor — Форматирование")
@allure.story("Проверка инструментов форматирования текста в редакторе")
@allure.title("Тест: Применение стилей и структурного форматирования в WYSIWYG редакторе")
@allure.description(
    "Проверяет работу основных инструментов форматирования WYSIWYG редактора (TinyMCE):\n"
    "1. Применение жирного, курсивного и подчеркнутого начертания.\n"
    "2. Изменение типа параграфа (заголовки, списки).\n"
    "3. Выравнивание текста.\n"
    "4. Вставка ссылок и изображений.\n"
    "5. Проверка корректности генерируемой HTML‑структуры."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_text_format(page: Page):
    """
    Проверяет работу инструментов форматирования в WYSIWYG редакторе:
    - навигацию и инициализацию редактора;
    - применение различных стилей к тексту;
    - проверку генерируемой HTML‑структуры;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу WYSIWYG редактора ---
    with allure.step("Клик по ссылке для перехода на страницу WYSIWYG редактора"):
        user.click_element(MainPageElms.LINK_WYSIWYG)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы WYSIWYG редактора"):
        elms = WysiwygEdPageElms()
        header_locator = page.locator(elms.HEADER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок страницы не отображается"

    # --- Шаг 5: Проверка инициализации редактора ---
    with allure.step("Проверка инициализации TinyMCE редактора"):
        is_initialized = page.evaluate("""() => {
            return typeof tinymce !== 'undefined' && tinymce.activeEditor !== null;
        }""")
        assert is_initialized, "Редактор TinyMCE не инициализирован"

    # === БЛОК 1: Базовое форматирование текста ===
    with allure.step("Применение стилей: жирный, курсив, подчеркивание"):
        styled_text = "Bold Italic Underline"

        page.evaluate(f"""() => {{
            tinymce.activeEditor.setContent('<p><b>{styled_text.split()[0]}</b> <i>{styled_text.split()[1]}</i> <u>{styled_text.split()[2]}</u></p>');
        }}""")

        page.wait_for_timeout(1000)

        content = page.evaluate("""() => {
            return tinymce.activeEditor.getContent();
        }""")

        assert "<strong>" in content, "Жирное начертание не применено"
        assert "<em>" in content, "Курсивное начертание не применено"
        assert "<u>" in content, "Подчеркивание не применено"

        allure.attach(
            content,
            name="HTML после базового форматирования",
            attachment_type=allure.attachment_type.TEXT
        )

    # === БЛОК 2: Структурное форматирование ===
    with allure.step("Сценарий: Создание заголовков и списков"):
        structural_html = (
            "<h1>Main Header</h1>"
            "<h2>Sub Header</h2>"
            "<ul>"
            "  <li>First item</li>"
            "  <li>Second item</li>"
            "</ul>"
            "<ol>"
            "  <li>Ordered first</li>"
            "  <li>Ordered second</li>"
            "</ol>"
        )

        page.evaluate(f"""() => {{
            tinymce.activeEditor.setContent('{structural_html}');
        }}""")

        page.wait_for_timeout(1000)
        content = page.evaluate("() => tinymce.activeEditor.getContent()")

        assert "<h1>" in content, "Заголовок H1 не создан"
        assert "<h2>" in content, "Заголовок H2 не создан"
        assert "<ul>" in content and "<li>" in content, "Маркированный список не создан"
        assert "<ol>" in content, "Нумерованный список не создан"

    # === БЛОК 3: Выравнивание текста ===
    with allure.step("Сценарий: Проверка выравнивания текста"):
        alignments = [
            "<p style='text-align:left'>Left aligned</p>",
            "<p style='text-align:center'>Center aligned</p>",
            "<p style='text-align:right'>Right aligned</p>"
        ]

        for alignment_html in alignments:
            # Извлекаем тип выравнивания (left/center/right) из нашей тестовой строки
            # Это нужно, чтобы знать, что именно искать в итоговом HTML, который изменит редактор
            target_align = alignment_html.split(':')[1].split("'")[0]

            # Применяем стиль через JS API
            page.evaluate("""(html) => {
                tinymce.activeEditor.setContent(html);
            }""", alignment_html)

            page.wait_for_timeout(500)

            content = page.evaluate("""() => {
                return tinymce.activeEditor.getContent();
            }""")

            # ПРОВЕРКА: Ищем подстроку "text-align: ...left" (или center/right)
            # TinyMCE может добавить пробелы, поэтому ищем шаблон, а не точную копию
            expected_pattern = f"text-align: {target_align}"

            # Также проверяем вариант без пробела после двоеточия (на всякий случай)
            expected_pattern_no_space = f"text-align:{target_align}"

            assert (expected_pattern in content or expected_pattern_no_space in content), \
                f"Выравнивание '{target_align}' не применено. Контент: {content}"

    # === БЛОК 4: Вставка медиа и ссылок ===
    with allure.step("Сценарий: Вставка ссылок и изображений"):
        # Формируем HTML один раз
        media_html = (
            "<p><a href='https://example.com' target='_blank'>Visit Example</a></p>"
            "<p><img src='https://via.placeholder.com/150' alt='Test Image' width='100'></p>"
        )

        # Передаем HTML вторым аргументом в page.evaluate, избегая f-строк внутри JS
        page.evaluate("""(html) => {
            tinymce.activeEditor.setContent(html);
        }""", media_html)

        page.wait_for_timeout(500)

        content = page.evaluate("""() => {
            return tinymce.activeEditor.getContent();
        }""")

        # Проверяем наличие ключевых элементов (игнорируя возможные изменения форматирования TinyMCE)
        assert "href='https://example.com'" in content or 'href="https://example.com"' in content, "Ссылка не вставлена"
        assert "<img" in content, "Изображение не вставлено"
        assert "src='https://via.placeholder.com/150'" in content or 'src="https://via.placeholder.com/150"' in content, "Атрибут src изображения не найден"

    # === БЛОК 5: Комплексная проверка HTML‑структуры ===
    # === БЛОК 5: Комплексная проверка HTML‑структуры ===
    with allure.step("Сценарий: Комплексная проверка корректности HTML‑структуры"):
        complex_content = (
            "<h1>Title</h1>"
            "<p><b>Bold text</b> and <i>italic text</i></p>"
            "<ul><li>Item 1</li><li>Item 2</li></ul>"
            "<a href='#'>Link</a>"
            "<img src='test.jpg' alt='Image'>"
        )

        # Передаем HTML как аргумент в JS‑функцию, избегая f‑строк внутри evaluate
        page.evaluate("""(html) => {
            tinymce.activeEditor.setContent(html);
        }""", complex_content)

        page.wait_for_timeout(500)

        content = page.evaluate("""() => {
            return tinymce.activeEditor.getContent();
        }""")

        # Проверяем наличие ключевых элементов (с учётом возможной нормализации кавычек TinyMCE)
        assert "<h1>" in content, "Заголовок H1 не вставлен"
        assert "<b>" in content or "<strong>" in content, "Жирный текст не применён"
        assert "<i>" in content or "<em>" in content, "Курсив не применён"
        assert "<ul>" in content and "<li>" in content, "Список не вставлен"
        assert "<a href" in content, "Ссылка не вставлена"
        assert "<img" in content, "Изображение не вставлено"

    # --- Фиксация результатов ---
    with allure.step("Фиксация результатов проверки форматирования"):
        allure.attach(
            f"Комплексная проверка форматирования:\n"
            f"- Базовое форматирование: ✓\n"
            f"- Структурное форматирование (H1, H2, UL, OL): ✓\n"
            f"- Выравнивание текста: ✓\n"
            f"- Вставка ссылок и изображений: ✓\n"
            f"- Корректность HTML‑структуры: ✓",
            name="Итоги проверки форматирования WYSIWYG",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Создание скриншота ---
    with allure.step("Создание скриншота страницы с отформатированным контентом"):
        screenshot_path = "./screenshots/wysiwyg_formatting_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы WYSIWYG (форматирование)",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успеха ---
    with allure.step("Тест завершён успешно: все проверки форматирования пройдены"):
        allure.attach(
            "✓ Редактор инициализирован корректно\n"
            "✓ Стили (жирный, курсив, подчеркивание) применяются\n"
            "✓ Структурное форматирование (заголовки, списки) работает\n"
            "✓ Выравнивание текста работает\n"
            "✓ Вставка ссылок и изображений работает\n"
            "✓ HTML‑структура соответствует ожиданиям",
            name="Итог проверки форматирования WYSIWYG Editor",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    print(f"\n✅ Тест форматирования WYSIWYG успешно пройден")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    print(f"📝 Финальный HTML:\n{content}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")