# tests/ui/test_file_upload_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.file_upload_page import FileUploadPageElms, FileUploadPage


@allure.feature("File Uploader Page")
@allure.story("Проверка навигации и базовых элементов страницы загрузки файлов")
@allure.title("Тест: Открытие страницы File Uploader и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы File Uploader:\n"
    "1. Переход на страницу File Uploader с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка, описания и ключевых элементов формы.\n"
    "4. Наличие области Drag-and-Drop и элементов управления.\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка реальной загрузки файла (клики, выбор файла) вынесена в отдельный тест."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_file_upload_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы File Uploader:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL.

    Проверка реальной загрузки файла (set_input_values, клик по кнопке)
    вынесена в отдельный тест, чтобы разделить сценарии Smoke и Functional.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу File Uploader ---
    with allure.step("Клик по ссылке для перехода на страницу File Uploader"):
        user.click_element(MainPageElms.LINK_FILEUPLOAD)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы File Uploader"):
        elms = FileUploadPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        upload_form_locator = page.locator(elms.UPLOAD_FORM)
        file_input_locator = page.locator(elms.FILE_INPUT)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        drag_drop_area_locator = page.locator(elms.DRAG_DROP_AREA)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        assert "/upload" in page.url, f"Ожидался URL с '/upload', но получен: {page.url}"

        # Проверяем только то, что реально видно пользователю сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert upload_form_locator.is_visible(), "Форма загрузки файлов не видна"
        assert file_input_locator.is_visible(), "Поле выбора файла не видно"
        assert submit_button_locator.is_visible(), "Кнопка отправки не видна"
        assert drag_drop_area_locator.is_visible(), "Область Drag-and-Drop не видна"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Проверка структуры формы (без взаимодействия) ---
    with allure.step("Проверка структуры формы загрузки"):
        # Убеждаемся, что форма имеет ожидаемые атрибуты
        form_method = upload_form_locator.get_attribute("method")
        form_enctype = upload_form_locator.get_attribute("enctype")

        assert form_method == "POST", f"Неверный метод формы: {form_method}"
        assert form_enctype == "multipart/form-data", f"Неверный enctype формы: {form_enctype}"

        # Проверяем тип поля ввода
        input_type = file_input_locator.get_attribute("type")
        assert input_type == "file", f"Поле ввода не является полем для файла: {input_type}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Форма загрузки: {'видна' if upload_form_locator.is_visible() else 'не видна'}\n"
            f"Метод формы: {form_method}\n"
            f"Enctype формы: {form_enctype}\n"
            f"Поле ввода файла: {'видно' if file_input_locator.is_visible() else 'не видно'}\n"
            f"Тип поля ввода: {input_type}\n"
            f"Кнопка отправки: {'видна' if submit_button_locator.is_visible() else 'не видна'}\n"
            f"Область Drag-and-Drop: {'видна' if drag_drop_area_locator.is_visible() else 'не видна'}\n"
            f"Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки базовых элементов File Uploader",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"file_upload_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="File Upload Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница File Uploader загружена корректно\n"
            "✓ URL соответствует ожидаемому (/file_upload)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Форма загрузки файлов присутствует и имеет корректные атрибуты\n"
            "✓ Поле ввода файла, кнопка отправки и область Drag-and-Drop видны\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) найдены\n"
            "⚠️ Проверка реальной загрузки файла (выбор файла, клик) вынесена в отдельный тест",
            name="Итог проверки открытия страницы File Uploader",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница File Uploader успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"📦 Форма загрузки: {'ВИДНА' if upload_form_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📥 Поле ввода файла: {'ВИДНО' if file_input_locator.is_visible() else 'НЕ ВИДНО'}")
    debug_print(f"🖱️ Кнопка отправки: {'ВИДНА' if submit_button_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📦 Область Drag-and-Drop: {'ВИДНА' if drag_drop_area_locator.is_visible() else 'НЕ ВИДНА'}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")