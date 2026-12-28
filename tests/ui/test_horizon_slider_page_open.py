# tests/ui/test_horizon_slider_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.horizon_slider_page import HorizonSliderPageElms, HorizonSliderPage

@allure.feature("Horizontal Slider")
@allure.story("Базовая проверка страницы Horizontal Slider")
@allure.title("Тест: Открытие страницы Horizontal Slider и валидация контента")
@allure.description(
    "Проверяет переход на страницу Horizontal Slider через меню, корректность URL, "
    "видимость заголовка, описания и ключевых элементов страницы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_horizon_slider_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Horizontal Slider через меню ---
    with allure.step("2. Переход на страницу Horizontal Slider через меню"):
        user.click_element(MainPageElms.LINK_HORIZONSLIDER)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("3. Локализация элементов страницы"):
        elms = HorizonSliderPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        slider_container_locator = page.locator(elms.SLIDER_CONTAINER)
        slider_locator = page.locator(elms.SLIDER)
        slider_value_locator = page.locator(elms.SLIDER_VALUE)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/horizontal_slider" in page.url, "Неверный URL: страница не перешла на /horizontal_slider"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=5000)
        description_locator.wait_for(state="visible", timeout=5000)

        assert header_locator.is_visible(), "Заголовок 'Horizontal Slider' не виден"
        assert description_locator.is_visible(), "Описание функциональности не видно"

        header_text = header_locator.inner_text()
        description_text = description_locator.inner_text()

    # --- Шаг 6: Проверка контейнера слайдера и его элементов ---
    with allure.step("6. Проверка видимости контейнера слайдера и основных элементов"):
        assert slider_container_locator.is_visible(), "Контейнер слайдера не виден"
        assert slider_locator.is_visible(), "Слайдер не виден"
        assert slider_value_locator.is_visible(), "Поле значения слайдера не видно"

        # Проверяем начальное значение (по требованию спецификации)
        initial_value = slider_value_locator.inner_text()
        assert initial_value == "0", f"Начальное значение должно быть '0', но получено: {initial_value}"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 8: Создание скриншота ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"horizon_slider_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Horizontal Slider",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Формирование отчёта ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Описание: {description_text}\n"
            f"Начальное значение слайдера: {initial_value}\n"
            f"Контейнер слайдера: виден\n"
            f"Слайдер: виден\n"
            f"Поле значения: видно\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы Horizontal Slider",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Horizontal Slider успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📝 Описание: {description_text}")
    debug_print(f"📊 Начальное значение слайдера: {initial_value}")
    debug_print(f"📸 Скриншот: {screenshot_path}")