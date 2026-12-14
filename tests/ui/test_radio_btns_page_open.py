# tests/ui/test_radio_buttons_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.radio_btns_page import RadioButtonsPageElms

@allure.feature("Radio Buttons")
@allure.story("Базовая проверка страницы с радио‑кнопками")
@allure.title("Тест: Открытие страницы Radio Buttons и валидация контента")
@allure.description(
    "Проверяет переход на страницу Radio Buttons с главной страницы, "
    "корректность URL, видимость заголовка, формы и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_radio_buttons_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Radio Buttons через меню ---
    with allure.step("2. Переход на страницу Radio Buttons через меню"):
        user.click_element(MainPageElms.LINK_RADBUT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = RadioButtonsPageElms()

        header_locator = page.locator(elms.HEADER)
        form_locator = page.locator(elms.RADIO_FORM)
        color_legend_locator = page.locator(elms.COLOR_LEGEND)
        sport_legend_locator = page.locator(elms.SPORT_LEGEND)
        blue_radio_locator = page.locator(elms.BLUE_RADIO)
        result_text_locator = page.locator(elms.RESULT_TEXT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/radio_buttons" in page.url, f"Ожидался URL с '/radio_buttons', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и формы ---
    with allure.step("5. Проверка видимости заголовка и формы"):
        assert header_locator.is_visible(), "Заголовок 'Radio Buttons' не виден"
        assert form_locator.is_visible(), "Форма с радио‑кнопками не видна"

    # --- Шаг 6: Проверка начального состояния радио‑кнопок ---
    with allure.step("6. Проверка начального состояния радио‑кнопок"):
        # Проверка заголовка группы «Favorite color»
        assert color_legend_locator.is_visible(), "Легенда 'Favorite color' не видна"

        # Проверка заголовка группы «Favorite sport»
        assert sport_legend_locator.is_visible(), "Легенда 'Favorite sport' не видна"

        # Проверка, что синяя кнопка отмечена по умолчанию
        assert blue_radio_locator.is_checked(), "Blue radio не отмечена по умолчанию"

        # Проверка начального результата
        initial_result = result_text_locator.text_content()
        assert initial_result == "Color: blue, Sport: none", f"Некорректный начальный результат: {initial_result}"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/radio_buttons_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Radio Buttons",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Начальный результат: {initial_result}\n"
            f"Blue radio отмечена: {blue_radio_locator.is_checked()}\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Radio Buttons",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Radio Buttons успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Начальный результат: {initial_result}")
        print(f"⚙️ Blue radio отмечена: {blue_radio_locator.is_checked()}")
        print(f"⚙️ Вспомогательные элементы: все найдены")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")
        print("="*50 + "\n")