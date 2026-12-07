# tests/ui/test_checkboxes_checked.py
import allure
from playwright.sync_api import Page, expect
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.checkboxes_page import CheckBoxesPageElms

@allure.feature("Работа с чекбоксами")
@allure.story("Проверка состояния чекбоксов на странице Checkboxes")
@allure.title("Тест: Открытие страницы Checkboxes и валидация состояния чекбоксов")
@allure.description(
    "Сценарий теста: "
    "1. Переход на главную страницу и навигация к странице Checkboxes. "
    "2. Клик по верхнему чекбоксу для активации проверки. "
    "3. Валидация URL и видимости заголовка страницы. "
    "4. Проверка общего количества чекбоксов (должно быть 2). "
    "5. Проверка количества отмеченных чекбоксов (должно быть 2). "
    "6. Фиксация результата (скриншот и детали страницы)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_checkboxes_checked(page: Page):
    # Инициализируем объект User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Checkboxes"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_CHECKBOXES)
        user.wait_sec(1)

    with allure.step("2. Активация проверки чекбоксов (клик по верхнему чекбоксу)"):
        user.click_element(elms.CHECKBOX_UPPER)  # кликаем по ссылке
        user.wait_sec(1)

    with allure.step("3. Инициализация локаторов элементов страницы"):
        elms = CheckBoxesPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        page_checkboxes = page.locator(elms.PAGE_CHECKBOXES)
        checked_checkboxes = page.locator(elms.CHECKED_CHECKBOXES)

    with allure.step("4. Проверка начального состояния страницы"):
        # Проверяем URL
        assert "/checkboxes" in page.url, "Неверный URL страницы"

        # Проверяем видимость заголовка
        assert page_header.is_visible(), "Заголовок страницы не виден"

        # Проверяем количество всех чекбоксов
        assert page_checkboxes.count() == 2, "Количество чекбоксов не соответствует ожидаемому (должно быть 2)"

        # Проверяем количество отмеченных чекбоксов
        assert checked_checkboxes.count() == 2, "Количество отмеченных чекбоксов не соответствует ожидаемому (должно быть 2)"

    with allure.step("5. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/open_checkboxes_page_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="checkboxes_screenshot", attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Всего чекбоксов: {page_checkboxes.count()}\n"
            f"Отмеченных чекбоксов: {checked_checkboxes.count()}"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Всего чекбоксов: {page_checkboxes.count()}")
        print("⏳ Ожидание 1,5 секунды...")
        print("📸 Скриншот сохранён как 'open_checkboxes_page_screenshot.png'")