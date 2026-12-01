# tests/ui/test_file_upload_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.file_upload_page import FileUploadPageElms

def test_file_upload_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_FILEUPLOAD)
    user.wait_sec(1)

    elms = FileUploadPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    page_upload = page.locator(elms.PAGE_UPLOAD)
    page_button = page.locator(elms.PAGE_BUTTON)
    page_area = page.locator(elms.PAGE_AREA)

    # проверки
    user.make_screenshot("file_upload_page_open")
    assert "/upload" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert page_upload.count() == 1, "Кнопка прикрепить"
    assert page_button.count() == 1, "Кнопка загрузить"
    assert page_area.count() == 1, "Область перетаскивания"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")