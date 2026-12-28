# tests/ui/test_resp_lay_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.resp_lay_page import RespLayPageElms

@allure.feature("Responsive Layout (Old)")
@allure.story("Базовая проверка старой страницы адаптивности")
@allure.title("Тест: Открытие страницы /responsive и валидация контента")
@allure.description(
    "Проверяет переход на страницу /responsive с главной страницы, "
    "корректность URL, видимость заголовка, описания и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_resp_lay_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Responsive через меню ---
    with allure.step("2. Переход на страницу Responsive через меню"):
        user.click_element(MainPageElms.LINK_RESPLAY)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = RespLayPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        brand_locator = page.locator(elms.BRAND_NAME)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)
        cards_container_locator = page.locator(elms.CARDS_CONTAINER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/responsive" in page.url, f"Ожидался URL с '/responsive', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок 'Responsive Layout' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка базовых элементов страницы ---
    with allure.step("6. Проверка базовых элементов страницы"):
        assert brand_locator.is_visible(), "Название бренда не видно"
        assert cards_container_locator.is_visible(), "Контейнер карточек не виден"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/resp_lay_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Responsive",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Бренд: виден\n"
            f"Контейнер карточек: виден\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Responsive Layout (Old)",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница /responsive успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"⚙️ Бренд: виден")
    debug_print(f"⚙️ Контейнер карточек: виден")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")