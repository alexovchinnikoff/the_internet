# tests/ui/test_add_two_elms_and_delete_both.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.add_remove_page import AddRemovePageElms


@allure.feature("Управление элементами интерфейса")
@allure.story("Проверка полного цикла: добавление и удаление элементов")
@allure.title("Тест: Добавление двух элементов и последующее удаление обоих")
@allure.description(
    "Тест проверяет сценарий: "
    "1. Переход на страницу Add/Remove Elements; "
    "2. Добавление двух элементов (два клика по 'Add Element'); "
    "3. Удаление второго добавленного элемента; "
    "4. Удаление первого добавленного элемента; "
    "5. Валидация того, что после удаления всех элементов остаётся только кнопка 'Add Element' и нет кнопок 'Delete'."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_add_two_elms_and_delete_both(page: Page):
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
        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

    with allure.step("4. Удаление элементов (сначала второго, затем первого)"):
        # Удаляем второй добавленный элемент
        user.click_element(elms.DELETE_SECOND)
        user.wait_sec(1)

        # Удаляем первый добавленный элемент
        user.click_element(elms.DELETE_FIRST)
        user.wait_sec(1)

    with allure.step("5. Проверка финального состояния интерфейса"):
        # Проверяем URL (с учётом возможного слэша в конце)
        assert "/add_remove_elements" in page.url, "Неверный URL страницы"

        # Проверяем видимость и количество элементов
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert add_button.is_visible(), "Кнопка 'Add Element' не видна"
        assert add_button.count() == 1, "Количество кнопок 'Add Element' не соответствует ожидаемому (должно быть 1)"

        # После удаления всех элементов кнопок 'Delete' быть не должно
        assert delete_buttons.count() == 0, "На странице должны отсутствовать кнопки удаления после удаления всех элементов"

    with allure.step("6. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/add_two_elms_and_delete_both_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="add_two_elms_and_delete_both_screenshot",
                           attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчёт вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Кнопок Add: {add_button.count()}\n"
            f"Кнопок Delete: {delete_buttons.count()}"
        )

        # Прикрепляем текст к отчёту Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)

        # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
        print(f"📄 Видна кнопка Add Button в количестве: {add_button.count()}")
        print(f"📄 Видна кнопка Delete в количестве: {delete_buttons.count()}")
        print("⏳ Ожидание 1,5 секунды...")
        print("📸 Скриншот сохранён как 'add_two_elms_and_delete_both_screenshot.png'")