# tests/ui/test_multi_window_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.modern_file_download_page import ModernFileDownloadPageElms

@allure.feature("Modern File Download")
@allure.story("Проверка различных способов скачивания файлов")
@allure.title("Тест: Скачивание файлов разными методами")
def test_modern_file_download(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_MODFILEDOWN)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = ModernFileDownloadPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/download_modern")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    assert page.locator(elms.NOTHING_DOWNLOADED_STATUS).is_visible(), \
        "Статус 'Nothing downloaded yet' не отображается"

    # 4. Тест скачивания через Blob
    page.click(elms.BLOB_DOWNLOAD_BUTTON)
    page.wait_for_timeout(2000)  # Ждём обновления статуса
    blob_status = page.text_content(elms.DOWNLOAD_STATUS)
    assert "Saved report.csv" in blob_status, f"Некорректный статус после Blob-скачивания: {blob_status}"

    # 5. Тест скачивания через Fetch
    page.click(elms.FETCH_DOWNLOAD_BUTTON)
    page.wait_for_timeout(3000)  # Ждём завершения Fetch
    fetch_status = page.text_content(elms.DOWNLOAD_STATUS)
    assert "Saved" in fetch_status, f"Некорректный статус после Fetch-скачивания: {fetch_status}"

    # 6. Тест скачивания через data URL
    page.click(elms.DATA_URL_DOWNLOAD_LINK)
    data_url_status = page.text_content(elms.DOWNLOAD_STATUS)
    assert "Saved hello.txt from a data URL" in data_url_status, \
        f"Некорректный статус после data URL-скачивания: {data_url_status}"

    # 7. Проверка серверных ссылок
    server_links = [
        elms.INLINE_FILE_LINK,
        elms.UTF8_FILE_LINK,
        elms.SPACES_FILE_LINK,
        elms.NO_NAME_FILE_LINK
    ]

    for link in server_links:
        assert page.locator(link).is_visible(), f"Серверная ссылка не видна: {link}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Статус после Blob: {blob_status}\n"
        f"Статус после Fetch: {fetch_status}\n"
        f"Статус после data URL: {data_url_status}\n"
        f"Все серверные ссылки доступны: {len(server_links)}",
        name="Детали проверки Modern File Download",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/modern_file_download_page.png")
    allure.attach.file(
        "./screenshots/modern_file_download_page.png",
        name="Modern File Download Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )