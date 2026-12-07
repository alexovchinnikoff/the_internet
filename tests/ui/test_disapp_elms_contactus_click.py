# tests/ui/test_disapp_elms_contactus_click.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms

@allure.feature("Работа с исчезающими элементами")
@allure.story("Проверка перехода по ссылке 'Contact Us' на странице Disappearing Elements")
@allure.title("Тест: Клик по ссылке 'Contact Us' и переход на страницу Contact Us")
@allure.description(
    "Сценарий теста: "
    "1. Переход на главную страницу и навигация к странице Disappearing Elements. "
    "2. Клик по ссылке 'Contact Us'. "
    "3. Валидация того, что после клика произошёл переход на страницу '/contact-us'. "
    "4. Фиксация результата (скриншот и детали страницы)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_disapp_elms_contactus_click(page: Page):
    # Инициализируем объект User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Disappearing Elements"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_DISAPPELMS)
        user.wait_sec(1)

    with allure.step("2. Клик по ссылке 'Contact Us'"):
        elms = DisAppElmsPageElms()
        user.click_element(elms.HREF_CONTACT)
        user.wait_sec(1)

    with allure.step("3. Проверка результата перехода"):
        # Проверяем, что после клика по 'Contact Us' URL изменился на '/contact-us'
        assert "/contact-us" in page.url, "Неверный URL страницы после клика по ссылке 'Contact Us'"

    with allure.step("4. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/disapp_elms_contactus_click_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="disapp_elms_contactus_click_screenshot", attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Переход выполнен успешно — страница содержит '/contact-us'"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print("⏳ Ожидание 1,5 секунд...")
        print("📸 Скриншот сохранён как 'disapp_elms_contactus_click_screenshot.png'")