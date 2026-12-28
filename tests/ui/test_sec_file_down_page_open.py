# tests/ui/test_sec_file_down_page_open.py
# tests/ui/test_sec_file_down_page_open.py

import os
import allure
import pytest
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.sec_file_down_page import SecFileDownPageElms

@pytest.mark.usefixtures("context")
@pytest.mark.parametrize("context", [{"username": "admin", "password": "admin"}], indirect=True)
@allure.feature("Secure File Downloader")
@allure.story("Проверка страницы загрузки файлов (с авторизацией)")
@allure.title("Тест: Авторизация и открытие страницы Secure File Downloader")
@allure.description(
    "Проверяет авторизацию пользователя (admin/admin), переход на страницу Secure File Downloader, "
    "корректность URL, наличие заголовка и списка ссылок для скачивания."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_sec_file_down_page_open(page: Page, screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Secure File Downloader ---
    with allure.step("2. Переход на страницу Secure File Downloader"):
        user.click_element(MainPageElms.LINK_SECFILE)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = SecFileDownPageElms()
        header_locator = page.locator(elms.HEADER)
        download_links_locator = page.locator(elms.ALL_DOWNLOAD_LINKS)
        footer_locator = page.locator(elms.FOOTER)
        flash_messages_locator = page.locator(elms.FLASH_MESSAGES)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/download_secure" in page.url, f"Ожидался URL с '/download_secure', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости и наличия элементов ---
    with allure.step("5. Проверка видимости основных элементов и наличия ссылок"):
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert flash_messages_locator.count() == 1, "Блок flash-сообщений отсутствует"
        assert footer_locator.is_visible(), "Футер страницы не виден"

        # Получаем ВСЕ ссылки для скачивания через общий локатор
        download_links_locator = page.locator(elms.ALL_DOWNLOAD_LINKS)
        links_count = download_links_locator.count()

        # ГЛАВНОЕ: Проверяем, что есть хоть какие-то ссылки
        assert links_count > 0, f"Не найдено ни одной ссылки для скачивания. Найдено: {links_count}"

        # Для отладки можно вывести количество найденных ссылок
        debug_print(f"✅ Найдено ссылок на файлы: {links_count} (список динамический)")

        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Количество ссылок на скачивание: {links_count}",
            name="Детали проверки страницы",
            attachment_type=allure.attachment_type.TEXT
        )

        # --- Шаг 6: Фиксация визуального состояния (Скриншот) ---
    with allure.step("6. Создание скриншота страницы"):
        screenshot_path = screenshot_dir / "sec_file_down_page.png"
        page.screenshot(path=str(screenshot_path))
        allure.attach.file(
            str(screenshot_path),
            name="Скриншот страницы Secure File Downloader",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 7: Финальный отчёт об успехе ---
    with allure.step("7. Тест завершён успешно"):
        allure.attach(
            "✓ Авторизация выполнена (admin/admin)\n"
            "✓ Страница загружена корректно\n"
            "✓ URL соответствует ожидаемому (/download_secure)\n"
            "✓ Заголовок и ссылки на файлы присутствуют\n"
            "✓ Скриншот сохранён",
            name="Итог проверки",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    debug_print(f"✅ Страница успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: '{header_locator.inner_text().strip()}'")
    debug_print(f"📂 Количество ссылок для скачивания: {links_count}")
