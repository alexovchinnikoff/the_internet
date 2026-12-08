# tests/ui/test_wysiwyg_ed_page_open.py
import allure
from playwright.sync_api import Page
from pages.wysiwyg_ed_page import WysiwygEdPageElms

@allure.feature("WYSIWYG Editor")
@allure.story("Проверка работы TinyMCE WYSIWYG редактора")
@allure.title("Тест: Ввод и форматирование текста в WYSIWYG редакторе")
def test_wysiwyg_editor(page: Page):
    elms = WysiwygEdPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/tinymce")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Проверка наличия текстового поля (основы редактора)
    assert page.locator(elms.EDITOR_TEXTAREA).is_visible(), "Текстовое поле не видно"

    # 4. Сценарий: Работа с редактором
    # Примечание: TinyMCE рендерит контент в iframe. Для корректной работы
    # используем JS API редактора, так как прямое взаимодействие с iframe
    # может быть нестабильным из-за политики безопасности браузера.

    # Вставляем HTML‑контент через API редактора
    page.evaluate("""() => {
        tinymce.activeEditor.setContent('<h1>Hello TinyMCE!</h1><p>This is a <strong>formatted</strong> paragraph with <em>emphasis</em>.</p>');
    }""")

    # Ждём появления контента в редакторе
    page.wait_for_timeout(1000)

    # 5. Проверка содержимого редактора
    content = page.evaluate("""() => {
        return tinymce.activeEditor.getContent();
    }""")

    assert "<h1>Hello TinyMCE!</h1>" in content, "Заголовок не добавлен в редактор"
    assert "<strong>formatted</strong>" in content, "Жирный текст не добавлен"
    assert "<em>emphasis</em>" in content, "Курсив не добавлен"

    # 6. Сценарий: Очистка редактора
    page.evaluate("""() => {
        tinymce.activeEditor.setContent('');
    }""")

    page.wait_for_timeout(500)

    empty_content = page.evaluate("""() => {
        return tinymce.activeEditor.getContent();
    }""")

    assert empty_content == "", "Редактор не очищен"

    # 7. Фиксация результата
    allure.attach(
        f"Заголовок: {page.text_content(elms.PAGE_HEADER)}\n"
        f"Содержимое редактора:\n{content}\n"
        f"Редактор успешно очищен: {empty_content == ''}",
        name="Детали проверки WYSIWYG Editor",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/wysiwyg_ed_page.png")
    allure.attach.file(
        "./screenshots/wysiwyg_ed_page.png",
        name="WYSIWYG Editor Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )