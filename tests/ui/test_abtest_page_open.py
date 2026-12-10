# tests/ui/test_abtest_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.abtest_page import ABTestPageElms

@allure.feature("A/B Testing")
@allure.story("Навигация на страницу A/B теста и проверка её содержимого")
@allure.title("Тест: Переход на страницу A/B теста и валидация базового контента")
@allure.description("Проверяет корректность перехода на страницу A/B теста, загрузку контента и наличие ключевых элементов.")
@allure.severity(allure.severity_level.CRITICAL)
def test_abtest_page_open(page: Page):
    """
    Проверяет полный сценарий открытия страницы A/B теста:
    - переход с главной страницы;
    - загрузка контента;
    - валидация URL и ключевых элементов;
    - фиксация результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу A/B теста ---
    with allure.step("Клик по ссылке для перехода на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_ABTEST)
        user.wait_sec(2)  # Увеличенное время для загрузки A/B страницы и рендеринга контента

    # --- Шаг 3: Инициализация локаторов элементов A/B страницы ---
    with allure.step("Локализация ключевых элементов страницы A/B теста"):
        elms = ABTestPageElms()
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        # Проверяем видимость основных элементов
        assert header_locator.is_visible(), "Заголовок страницы A/B теста не отображается"
        assert description_locator.is_visible(), "Описание страницы A/B теста не отображается"

    # --- Шаг 4: Валидация URL и содержимого ---
    with allure.step("Проверка корректности URL и непустоты контента"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/abtest" in page.url, f"Ожидался URL с '/abtest', но получен: {page.url}"

        # Получаем текст элементов
        header_text = header_locator.inner_text().strip()
        description_text = description_locator.inner_text().strip()

        # Проверяем, что контент не пустой
        assert header_text, "Заголовок страницы A/B теста пустой"
        assert description_text, "Описание страницы A/B теста пустое"

        allure.attach(
            f"Текущий URL: {page.url}\n"
            f"Заголовок: '{header_text}'\n"
            f"Описание: '{description_text}'",
            name="Проверяемый контент страницы A/B теста",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Фиксация визуального состояния страницы ---
    with allure.step("Создание скриншота и прикрепление к отчёту"):
        screenshot_path = "./screenshots/abtest_page_screenshot.png"  # Относительный путь — безопаснее
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы A/B теста",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все ключевые элементы присутствуют"):
        allure.attach(
            "✓ Страница A/B теста загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание не пустые\n"
            "✓ Все основные элементы видны",
            name="Итог проверки страницы A/B теста",
            attachment_type=allure.attachment_type.TEXT
        )
# --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {header_text}")
    print(f"📄 Текст описания: {description_text}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")