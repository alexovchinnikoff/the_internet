# tests/ui/test_file_down_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.file_down_page import FileDownPageElms, FileDownPage

@allure.feature("File Downloader")
@allure.story("Проверка списка файлов и скачивание")
@allure.title("Тест: Список файлов и клик по ссылке скачивания")
def test_file_downloader_list_and_click(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FILEDOWN)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FileDownPageElms()

    # 1. Переход на страницу
    page.goto(FileDownPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.HEADER).is_visible(), "Заголовок 'File Downloader' не виден"

    # 3. Проверка контейнера с файлами
    container = page.locator(elms.DOWNLOAD_CONTAINER)
    assert container.is_visible(), "Контейнер с файлами не виден"

    # 4. Получаем все ссылки на скачивание
    download_links = page.locator(elms.ALL_DOWNLOAD_LINKS)
    link_count = download_links.count()
    assert link_count > 0, f"Не найдено ни одной ссылки для скачивания. Ожидалось > 0"

    allure.attach(
        f"URL: {page.url}\n"
        f"Количество файлов: {link_count}",
        name="Детали проверки списка файлов",
        attachment_type=allure.attachment_type.TEXT
    )

    # 5. Проверяем наличие конкретных типов файлов
    assert page.locator(elms.PDF_FILE).count() > 0, "Не найдено ни одного PDF-файла"
    assert page.locator(elms.TXT_FILE).count() > 0, "Не найдено ни одного текстового файла"
    assert page.locator(elms.PNG_FILE).count() > 0, "Не найдено ни одного PNG-файла"

    # 6. Кликаем на конкретный файл (например, sample.pdf)
    sample_pdf_link = page.locator(elms.SAMPLE_PDF)
    sample_pdf_link.click()

    # 7. Ждем начала скачивания (можно проверить через download event в Playwright)
    # В реальном тесте здесь можно добавить ожидание события download
    page.wait_for_timeout(1000)  # Простая пауза для демонстрации

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    page.screenshot(path="./screenshots/file_download_page.png")
    allure.attach.file(
        "./screenshots/file_download_page.png",
        name="File Downloader Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )