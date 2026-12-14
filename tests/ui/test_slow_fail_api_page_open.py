# tests/ui/test_slow_fail_api_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.slow_fail_api_page import SlowFailApiPageElms

@allure.feature("Slow & Failing API")
@allure.story("Базовая проверка страницы с настройками медленного API")
@allure.title("Тест: Открытие страницы Slow & Failing API и валидация контента")
@allure.description(
    "Проверяет переход на страницу Slow & Failing API с главной страницы, "
    "корректность URL, видимость заголовка, описания и основных элементов формы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_fail_api_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Slow & Failing API через меню ---
    with allure.step("2. Переход на страницу Slow & Failing API через меню"):
        user.click_element(MainPageElms.LINK_SLOWFAIL)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = SlowFailApiPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        form_locator = page.locator(elms.API_OPTIONS_FORM)
        status_text_locator = page.locator(elms.STATUS_TEXT)
        attempts_list_locator = page.locator(elms.ATTEMPTS_LIST)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/slow_api" in page.url, f"Ожидался URL с '/slow_api', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок страницы 'Slow & Failing API' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка начального состояния статуса и списка попыток ---
    with allure.step("6. Проверка начального состояния API"):
        initial_status = status_text_locator.inner_text().strip()
        assert initial_status == "Not called yet", f"Некорректный начальный статус: {initial_status}"
        assert attempts_list_locator.text_content() == "", "Список попыток не пуст"

    # --- Шаг 7: Проверка наличия формы настроек API ---
    with allure.step("7. Проверка наличия формы настроек API"):
        assert form_locator.is_visible(), "Форма настроек API не найдена"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = "./screenshots/slow_fail_api_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Slow & Failing API",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Начальный статус API: {initial_status}\n"
            f"Форма настроек: найдена\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Slow & Failing API",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Slow & Failing API успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {desc_locator.inner_text()}")
        print(f"⚙️ Начальный статус API: {initial_status}")
        print(f"📊 Форма настроек API: видна")
        print(f"⚙️ Вспомогательные элементы: все найдены")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")
        print("="*50 + "\n")