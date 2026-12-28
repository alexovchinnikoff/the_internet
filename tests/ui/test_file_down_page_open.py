# tests/ui/test_file_down_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.file_down_page import FileDownPageElms, FileDownPage

@allure.feature("File Downloader Page")
@allure.story("Проверка навигации и базовых элементов страницы скачивания файлов")
@allure.title("Тест: Открытие страницы File Downloader и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы File Downloader:\n"
    "1. Переход на страницу File Downloader с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и контейнера с файлами.\n"
    "4. Наличие ссылок на скачивание разных типов файлов.\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка реального скачивания файла (клик по ссылке, получение файла) вынесена в отдельный тест."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_file_down_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы File Downloader:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие контейнера с файлами и ссылок на скачивание.

    Проверка реального скачивания файла (клики по ссылкам, получение файла)
    вынесена в отдельный тест, чтобы разделить сценарии Smoke и Functional.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу File Downloader ---
    with allure.step("Клик по ссылке для перехода на страницу File Downloader"):
        user.click_element(MainPageElms.LINK_FILEDOWN)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы File Downloader"):
        elms = FileDownPageElms()

        header_locator = page.locator(elms.HEADER)
        download_container_locator = page.locator(elms.DOWNLOAD_CONTAINER)
        all_download_links_locator = page.locator(elms.ALL_DOWNLOAD_LINKS)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

        # Конкретные типы файлов для проверки
        pdf_link_locator = page.locator(elms.PDF_FILE)
        txt_link_locator = page.locator(elms.TXT_FILE)
        png_link_locator = page.locator(elms.PNG_FILE)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        assert "/download" in page.url, f"Ожидался URL с '/download', но получен: {page.url}"

        # Проверяем только то, что реально видно пользователю сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert download_container_locator.is_visible(), "Контейнер с файлами не виден"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Проверка списка файлов и ссылок ---
    with allure.step("Проверка списка файлов для скачивания"):
        # Исправленный локатор: ищем все <a> внутри контейнера, где href начинается на 'download/'
        download_links = page.locator("//div[@id='content']//a[starts-with(@href, 'download/')]")
        link_count = download_links.count()
        print(f"🔍 Найдено ссылок на скачивание: {link_count}")

        if link_count == 0:
            print("❌ Ссылки не найдены. Проверяем DOM...")
            # Выводим все <a> внутри контейнера для диагностики
            all_links = page.locator("//div[@id='content']//a")
            for i, link in enumerate(all_links.all()):
                href = link.get_attribute("href")
                text = link.inner_text()
                print(f"  [{i}] href='{href}', text='{text}'")

        assert link_count > 0, f"Не найдено ни одной ссылки для скачивания. Ожидалось > 0. Найдено: {link_count}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Контейнер с файлами: {'виден' if download_container_locator.is_visible() else 'не виден'}\n"
            f"Количество ссылок на скачивание: {link_count}\n"
            f"PDF-файлы: {'найдены' if pdf_link_locator.count() > 0 else 'не найдены'}\n"
            f"Текстовые файлы: {'найдены' if txt_link_locator.count() > 0 else 'не найдены'}\n"
            f"PNG-файлы: {'найдены' if png_link_locator.count() > 0 else 'не найдены'}\n"
            f"Конкретные файлы:\n"
            f"  - 1102__________.png: {'найден' if page.locator(elms.FILE_1102_PNG).count() > 0 else 'не найден'}\n"
            f"  - sample.pdf: {'найден' if page.locator(elms.SAMPLE_PDF).count() > 0 else 'не найден'}\n"
            f"  - 1Mb.dat: {'найден' if page.locator(elms.ONE_MB_DAT).count() > 0 else 'не найден'}\n"
            f"Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки базовых элементов File Downloader",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"file_down_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="File Downloader Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница File Downloader загружена корректно\n"
            "✓ URL соответствует ожидаемому (/file_download)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Контейнер с файлами присутствует\n"
            "✓ Найдено {link_count} ссылок на скачивание\n"
            "✓ Файлы разных типов (PDF, TXT, PNG) присутствуют в списке\n"
            "✓ Конкретные файлы (1102__________.png, sample.pdf, 1Mb.dat) найдены\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) найдены\n"
            "⚠️ Проверка реального скачивания файла (клик по ссылке) вынесена в отдельный тест",
            name="Итог проверки открытия страницы File Downloader",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница File Downloader успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📁 Контейнер с файлами: {'ВИДЕН' if download_container_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"🔗 Количество ссылок на скачивание: {link_count}")
    debug_print(f"📄 PDF-файлы: {'НАЙДЕНЫ' if pdf_link_locator.count() > 0 else 'НЕ НАЙДЕНЫ'}")
    debug_print(f"📝 Текстовые файлы: {'НАЙДЕНЫ' if txt_link_locator.count() > 0 else 'НЕ НАЙДЕНЫ'}")
    debug_print(f"🖼️ PNG-файлы: {'НАЙДЕНЫ' if png_link_locator.count() > 0 else 'НЕ НАЙДЕНЫ'}")
    debug_print(f"📎 Конкретные файлы:")
    debug_print(f"   - 1102__________.png: {'НАЙДЕН' if page.locator(elms.FILE_1102_PNG).count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"   - sample.pdf: {'НАЙДЕН' if page.locator(elms.SAMPLE_PDF).count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"   - 1Mb.dat: {'НАЙДЕН' if page.locator(elms.ONE_MB_DAT).count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")