# tests/ui/test_nat_dial_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.nat_dial_page import NatDialPageElms

@allure.feature("Native Dialog")
@allure.story("Базовая проверка страницы с нативными диалогами")
@allure.title("Тест: Открытие страницы Native Dialog и валидация контента")
@allure.description(
    "Проверяет переход на страницу с нативными диалогами, "
    "корректность URL и наличие основных элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_nat_dial_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Native Dialog через меню ---
    with allure.step("2. Переход на страницу Native Dialog через меню"):
        user.click_element(MainPageElms.LINK_NATDIAL)
        # Даём время на загрузку страницы
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = NatDialPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        open_modal_btn_locator = page.locator(elms.OPEN_MODAL_BTN)
        open_non_modal_btn_locator = page.locator(elms.OPEN_NON_MODAL_BTN)
        result_text_locator = page.locator(elms.RESULT_TEXT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/dialog" in page.url, f"Ожидался URL с '/dialog', но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка заголовка и описания"):
        # Ждём появления заголовка
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Native Dialog' не виден"

        # Ждём описания и проверяем его видимость
        desc_locator.wait_for(state="visible", timeout=10000)
        assert desc_locator.is_visible(), "Описание страницы не видно"
        desc_text = desc_locator.inner_text()
        assert "dialog" in desc_text.lower(), f"В описании отсутствует ключевое слово 'dialog'. Текст: '{desc_text}'"

    # --- Шаг 6: Проверка кнопок управления ---
    with allure.step("6. Проверка кнопок управления"):
        open_modal_btn_locator.wait_for(state="visible", timeout=5000)
        open_non_modal_btn_locator.wait_for(state="visible", timeout=5000)

        assert open_modal_btn_locator.is_visible(), "Кнопка открытия модального диалога не видна"
        assert open_non_modal_btn_locator.is_visible(), "Кнопка открытия немодального диалога не видна"

    # --- Шаг 7: Проверка начального состояния результата ---
    with allure.step("7. Проверка начального состояния результата"):
        result_text_locator.wait_for(state="visible", timeout=5000)
        initial_result = result_text_locator.text_content()
        assert initial_result == "No dialog opened yet", f"Некорректный начальный текст: {initial_result}"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"native_dialog_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Native Dialog",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_text}\n"
            f"Кнопки: видны\n"
            f"Результат: '{initial_result}'\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Native Dialog",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Native Dialog успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_text}")
    debug_print(f"🔘 Кнопки управления: все найдены")
    debug_print(f"📝 Результат: '{initial_result}'")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")