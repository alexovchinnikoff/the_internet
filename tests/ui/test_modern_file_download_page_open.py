# tests/ui/test_multi_window_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.modern_file_download_page import ModernFileDownloadPageElms

@allure.feature("Modern File Download")
@allure.story("Базовая проверка страницы скачивания файлов")
@allure.title("Тест: Открытие страницы Modern File Download и валидация контента")
@allure.description(
    "Проверяет переход на страницу с современными способами скачивания, "
    "корректность URL, видимость заголовка, описания и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_modern_file_download_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Modern File Download через меню ---
    with allure.step("2. Переход на страницу Modern File Download через меню"):
        user.click_element(MainPageElms.LINK_MODFILEDOWN)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = ModernFileDownloadPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        blob_btn_locator = page.locator(elms.BLOB_DOWNLOAD_BUTTON)
        fetch_btn_locator = page.locator(elms.FETCH_DOWNLOAD_BUTTON)
        data_url_link_locator = page.locator(elms.DATA_URL_DOWNLOAD_LINK)
        status_locator = page.locator(elms.DOWNLOAD_STATUS)
        nothing_downloaded_locator = page.locator(elms.NOTHING_DOWNLOADED_STATUS)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)
        # --- Шаг 4: Валидация URL ---
        with allure.step("4. Проверка корректности URL"):
            assert "/download_modern" in page.url, f"Ожидался URL с '/download_modern', но получен: {page.url}"

        # --- Шаг 5: Проверка видимости заголовка и описания ---
        with allure.step("5. Проверка видимости заголовка и описания"):
            header_locator.wait_for(state="visible", timeout=10000)
            assert header_locator.is_visible(), "Заголовок 'Modern File Download' не виден"

            assert desc_locator.is_visible(), "Описание страницы не видно"
            desc_text = desc_locator.inner_text()
            assert "Downloads that don't come from a plain link to a file on the server" in desc_text, \
                f"В описании отсутствует ключевая фраза. Текст: '{desc_text}'"

        # --- Шаг 6: Проверка начального состояния статуса скачивания ---
        with allure.step("6. Проверка начального состояния статуса"):
            nothing_downloaded_locator.wait_for(state="visible", timeout=3000)
            assert nothing_downloaded_locator.is_visible(), \
                "Статус 'Nothing downloaded yet' не отображается"

        # --- Шаг 7: Проверка кнопок и ссылок скачивания ---
        with allure.step("7. Проверка наличия элементов скачивания"):
            blob_btn_locator.wait_for(state="visible", timeout=3000)
            fetch_btn_locator.wait_for(state="visible", timeout=3000)
            data_url_link_locator.wait_for(state="visible", timeout=3000)

            assert blob_btn_locator.is_visible(), "Кнопка Blob-скачивания не видна"
            assert fetch_btn_locator.is_visible(), "Кнопка Fetch-скачивания не видна"
            assert data_url_link_locator.is_visible(), "Ссылка data URL-скачивания не видна"

        # --- Шаг 8: Проверка серверных ссылок ---
        with allure.step("8. Проверка серверных ссылок"):
            server_links = [
                elms.INLINE_FILE_LINK,
                elms.UTF8_FILE_LINK,
                elms.SPACES_FILE_LINK,
                elms.NO_NAME_FILE_LINK
            ]

            for link in server_links:
                link_locator = page.locator(link)
                assert link_locator.is_visible(), f"Серверная ссылка не видна: {link}"

        # --- Шаг 9: Проверка вспомогательных элементов ---
        with allure.step("9. Проверка вспомогательных элементов страницы"):
            assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
            assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
            assert footer_locator.is_visible(), "Подвал страницы не виден"

        # --- Шаг 10: Фиксация визуального состояния (Скриншот) ---
        with allure.step("10. Создание скриншота страницы"):
            screenshot_path = "./screenshots/modern_file_download_page.png"
            page.screenshot(path=screenshot_path)
            allure.attach.file(
                screenshot_path,
                name="Скриншот страницы Modern File Download",
                attachment_type=allure.attachment_type.PNG
            )

        # --- Финальный отчёт ---
        with allure.step("11. Тест завершён успешно"):
            allure.attach(
                f"URL: {page.url}\n"
                f"Заголовок: {header_locator.inner_text()}\n"
                f"Описание: {desc_text}\n"
                f"Начальный статус: 'Nothing downloaded yet'\n"
                f"Элементы скачивания: все видны\n"
                f"Серверные ссылки: все найдены\n"
                f"Вспомогательные элементы: проверены\n"
                f"Скриншот сохранён: {screenshot_path}",
                name="Итог проверки Modern File Download",
                attachment_type=allure.attachment_type.TEXT
            )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Modern File Download успешно загружена")
            print(f"📍 URL: {page.url}")
            print(f"📄 Заголовок: {header_locator.inner_text()}")
            print(f"📝 Описание: {desc_text}")
            print(f"🔽 Элементы скачивания: все найдены")
            print(f"🌐 Серверные ссылки: все доступны")
            print(f"⚙️ Вспомогательные элементы: все найдены")
            print(f"📸 Скриншот: {screenshot_path}")
            print("✅ Все проверки пройдены")