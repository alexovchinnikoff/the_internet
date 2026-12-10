# tests/ui/test_checkboxes_page_open.py
import allure
from playwright.sync_api import Page, expect
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.checkboxes_page import CheckBoxesPage, CheckBoxesPageElms

@allure.feature("Работа с чекбоксами")
@allure.story("Проверка открытия страницы Checkboxes")
@allure.title("Тест: Открытие страницы Checkboxes и валидация структуры")
@allure.description(
    "Сценарий теста: "
    "1. Переход на главную страницу и навигация к странице Checkboxes. "
    "2. Валидация URL страницы. "
    "3. Проверка видимости заголовка страницы. "
    "4. Проверка наличия и количества чекбоксов (должно быть 2). "
    "5. Фиксация результата (скриншот и детали страницы)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_checkboxes_page_open(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_CHECKBOXES)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = CheckBoxesPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        page_checkboxes = page.locator(elms.PAGE_CHECKBOXES)

    with allure.step("3. Проверка состояния страницы и элементов"):
        # Проверяем URL
        assert "/checkboxes" in page.url, "Неверный URL страницы"

        # Проверяем видимость заголовка
        assert page_header.is_visible(), "Заголовок страницы не виден"

        # Проверяем количество чекбоксов
        assert page_checkboxes.count() == 2, "Количество чекбоксов не соответствует ожидаемому (должно быть 2)"

    with allure.step("4. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/open_checkboxes_page_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="checkboxes_screenshot", attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Количество чекбоксов: {page_checkboxes.count()}"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Количество чекбоксов: {page_checkboxes.count()}")
        print("⏳ Ожидание 1,5 секунды...")
        print("📸 Скриншот сохранён как 'open_checkboxes_page_screenshot.png'")