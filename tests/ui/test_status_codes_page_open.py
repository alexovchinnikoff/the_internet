# tests/ui/test_status_codes_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.status_codes_page import StatusCodesPageElms

@allure.feature("Status Codes")
@allure.story("Базовая проверка страницы статус‑кодов")
@allure.title("Тест: Переход на страницу статус‑кодов и валидация контента")
@allure.description("Проверяет переход на страницу, наличие списка кодов, ссылок и корректность URL.")
@allure.severity(allure.severity_level.CRITICAL)
def test_status_codes_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную ---
    with allure.step("1. Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу статус‑кодов через меню ---
    with allure.step("2. Переход на страницу статус‑кодов"):
        user.click_element(MainPageElms.LINK_STATUSCODES)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация элементов страницы"):
        elms = StatusCodesPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        list_locator = page.locator(elms.STATUS_CODES_LIST)
        iana_link = page.locator(elms.IANA_STATUS_CODES_LINK)

    # --- Шаг 4: Проверка видимости ключевых блоков ---
    with allure.step("4. Проверка видимости основных элементов"):
        assert header_locator.is_visible(), "Заголовок 'Status Codes' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"
        assert list_locator.is_visible(), "Список статус‑кодов не виден"
        assert iana_link.is_visible(), "Ссылка на IANA не видна"

        # Дополнительная проверка текста описания
        desc_text = desc_locator.inner_text()
        assert "Some standard status codes" in desc_text, "Текст описания не содержит ожидаемой фразы"

    # --- Шаг 5: Проверка ссылок на отдельные статус‑коды ---
    with allure.step("5. Проверка ссылок на отдельные статус‑коды"):
        status_codes = [
            (elms.STATUS_200_LINK, "200"),
            (elms.STATUS_301_LINK, "301"),
            (elms.STATUS_404_LINK, "404"),
            (elms.STATUS_500_LINK, "500"),
        ]

        for locator, code in status_codes:
            link = page.locator(locator)
            assert link.is_visible(), f"Ссылка на статус {code} не видна"
            href = link.get_attribute("href")
            assert f"status_codes/{code}" in href, f"Неверный URL для статуса {code}: {href}"

    # --- Шаг 6: Валидация URL ---
    with allure.step("6. Проверка URL страницы"):
        assert "/status_codes" in page.url, f"Ожидался URL с '/status_codes', но получен: {page.url}"

    # --- Шаг 7: Скриншот и отчёт ---
    with allure.step("7. Фиксация результата (Скриншот)"):
        screenshot_path = screenshot_dir /"status_codes_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы статус‑кодов",
            attachment_type=allure.attachment_type.PNG
        )

    with allure.step("8. Итог теста"):
        allure.attach(
            "✓ Страница загружена\n"
            "✓ Заголовок и описание видны\n"
            "✓ Список статус‑кодов найден (//div[@class='example']//ul)\n"
            "✓ Все 4 ссылки (200, 301, 404, 500) проверены\n"
            "✓ Ссылка на IANA активна\n"
            "✓ Скриншот сохранён",
            name="Результат проверки",
            attachment_type=allure.attachment_type.TEXT
        )
    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"✅ Страница успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: '{header_locator.inner_text().strip()}'")
    debug_print(
        f"📝 Описание содержит фразу 'Some standard status codes': {'ДА' if 'Some standard status codes' in desc_text else 'НЕТ'}")
    debug_print(f"🔗 Ссылка IANA видна: {iana_link.is_visible()}")

    debug_print("\n🔍 Проверка ссылок на коды:")
    for locator, code in status_codes:
        link = page.locator(locator)
        href = link.get_attribute("href")
        debug_print(f"   - Статус {code}: {'✅ ВИДНА' if link.is_visible() else '❌ НЕ ВИДНА'} | URL: {href}")

    debug_print("\n🆗 Статус: Все базовые проверки пройдены")