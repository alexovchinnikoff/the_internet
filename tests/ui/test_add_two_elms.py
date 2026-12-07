# tests/ui/test_add_two_elms.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.add_remove_page import AddRemovePageElms


@allure.feature("Управление элементами интерфейса")
@allure.story("Проверка добавления нескольких элементов")
@allure.title("Тест: Добавление двух элементов на странице Add/Remove")
@allure.description(
    "Тест проверяет сценарий: "
    "1. Переход на страницу Add/Remove Elements; "
    "2. Двукратное нажатие кнопки 'Add Element'; "
    "3. Валидацию того, что после двух кликов появилось ровно две кнопки 'Delete'; "
    "4. Проверку видимости каждой из кнопок удаления отдельно."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_add_two_elms(page: Page):
    # Инициализируем класс User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Add/Remove Elements"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_ADDREMOVEELMS)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов страницы"):
        elms = AddRemovePageElms()
        page_header = page.locator(elms.HEADER)
        add_button = page.locator(elms.ADD_BUTTON)
        delete_buttons = page.locator(elms.DELETE_BUTTONS)

    with allure.step("3. Добавление двух элементов"):
        # Первый клик
        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

        # Второй клик
        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

    with allure.step("4. Проверка результатов добавления элементов"):
        # Проверяем URL (с учетом возможного слэша в конце)
        assert "/add_remove_elements" in page.url, "Неверный URL страницы"

        # Проверяем видимость и количество элементов
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert add_button.is_visible(), "Кнопка 'Add Element' не видна"
        assert add_button.count() == 1, "Количество кнопок 'Add Element' не соответствует ожидаемому (должно быть 1)"

        # Проверяем наличие кнопок удаления
        assert delete_buttons.first.is_visible(), "Первая кнопка 'Delete' не видна"
        assert delete_buttons.nth(1).is_visible(), "Вторая кнопка 'Delete' не видна"
        assert delete_buttons.count() == 2, "Количество кнопок 'Delete' не соответствует ожидаемому (должно быть 2)"

    with allure.step("5. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/add_two_elms_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчету Allure
        allure.attach.file(screenshot_path, name="add_two_elms_screenshot", attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчет вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Кнопок Add: {add_button.count()}\n"
            f"Кнопок Delete: {delete_buttons.count()}"
        )

        # Прикрепляем текст к отчету Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Видна кнопка Add Button в количестве: {add_button.count()}")
        print(f"📄 Видна кнопка Delete в количестве: {delete_buttons.count()}")
        print("⏳ Ожидание 1,5 секунды...")
        print("📸 Скриншот сохранен как 'add_two_elms_screenshot.png'")