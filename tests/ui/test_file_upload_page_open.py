# tests/ui/test_file_upload_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.file_upload_page import FileUploadPageElms, FileUploadPage

@allure.feature("File Uploader")
@allure.story("Загрузка файла через форму и Drag-and-Drop")
@allure.title("Тест: Загрузка файла через поле ввода и кнопку")
def test_file_upload_via_input(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FILEUPLOAD)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FileUploadPageElms()

    # 1. Переход на страницу
    page.goto(FileUploadPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'File Uploader' не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Текст описания не виден"

    # 3. Проверяем видимость формы и её элементов
    form = page.locator(elms.UPLOAD_FORM)
    assert form.is_visible(), "Форма загрузки файлов не видна"

    file_input = page.locator(elms.FILE_INPUT)
    submit_btn = page.locator(elms.SUBMIT_BUTTON)
    drag_drop_area = page.locator(elms.DRAG_DROP_AREA)

    assert file_input.is_visible(), "Поле выбора файла не видно"
    assert submit_btn.is_visible(), "Кнопка отправки не видна"
    assert drag_drop_area.is_visible(), "Область Drag-and-Drop не видна"

    # 4. Выбираем файл через поле ввода
    file_path = "./test_files/sample.txt"  # Путь к тестовому файлу
    file_input.set_input_values([file_path])

    # 5. Кликаем по кнопке отправки
    submit_btn.click()
    page.wait_for_timeout(2000)  # Ждём обновления интерфейса

    # 6. Проверяем появление превью файла и значка успеха
    preview = page.locator(elms.DROPZONE_PREVIEW)
    success_mark = page.locator(elms.DROPZONE_SUCCESS_MARK)
    filename = page.locator(elms.DROPZONE_FILENAME)

    assert preview.is_visible(), "Превью файла не появилось"
    assert success_mark.is_visible(), "Значок успеха не появился"
    assert filename.inner_text() == "sample.txt", f"Ожидалось имя 'sample.txt', но получено: {filename.inner_text()}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Файл загружен: {filename.inner_text()}\n"
        f"Статус: УСПЕХ",
        name="Детали проверки загрузки файла",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/file_upload_page.png")
    allure.attach.file(
        "./screenshots/file_upload_page.png",
        name="File Upload Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )