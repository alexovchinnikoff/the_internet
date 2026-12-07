# tests/ui/test_broken_images_page_open.py
import allure
from playwright.sync_api import Page, expect
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.broken_imgs_page import BrokenImgsPage, BrokenImgsPageElms

@allure.feature("Работа с изображениями")
@allure.story("Проверка страницы с битыми изображениями")
@allure.title("Тест: Открытие страницы с битыми изображениями и валидация контента")
@allure.description(
    "Сценарий теста: "
    "1. Переход на главную страницу и навигация к странице Broken Images. "
    "2. Клик по области с изображениями для активации проверки. "
    "3. Валидация URL, видимости заголовка и изображений. "
    "4. Проверка количества изображений (должно быть 3). "
    "5. Фиксация результата (скриншот и детали страницы)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_broken_imgs_page_open(page: Page):
    # Инициализируем объект User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Broken Images"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_BROKENIMGS)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов страницы Broken Images"):
        elms = BrokenImgsPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        page_images = page.locator(elms.PAGE_IMAGES)

    with allure.step("3. Активация проверки изображений (клик по области с картинками)"):
        user.click_element(elms.PAGE_IMAGES)  # вызываем клик по элементу
        user.wait_sec(1)

    with allure.step("4. Проверка начального состояния страницы"):
        assert "/broken_images" in page.url, "Неверный URL страницы"
        assert page_header.is_visible(), "Заголовок страницы не виден"

        # Проверяем количество
        assert page_images.count() == 3, "Количество изображений не соответствует ожидаемому (должно быть 3)"

        # Проверяем каждую картинку отдельно
        for i in range(3):
            img = page_images.nth(i)
            assert img.is_visible(), f"Картинка номер {i + 1} не видна"

    with allure.step("5. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/open_broken_images_page_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="broken_images_screenshot", attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Количество изображений: {page_images.count()}"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Количество картинок: {page_images.count()}")
        print("⏳ Ожидание 1,5 секунд...")
        print("📸 Скриншот сохранён как 'open_broken_images_page_screenshot.png'")