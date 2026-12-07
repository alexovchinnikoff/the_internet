# tests/ui/test_dropdown_opt2_click.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dropdown_page import DropDownPageElms


@allure.feature("Работа с выпадающим списком (Dropdown)")
@allure.story("Выбор опции 2 в выпадающем списке")
@allure.title("Тест: Открытие страницы Dropdown и выбор опции 2")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу Dropdown; "
    "2) корректность URL; "
    "3) видимость заголовка и выпадающего списка; "
    "4) количество элементов в списке; "
    "5) возможность выбора опции 2 и проверку её активации."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dropdown_opt2_click(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы и подготовка к переходу"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")
        page.wait_for_selector(MainPageElms.LINK_DROPDOWN)

    with allure.step("2. Переход на страницу Dropdown"):
        user.click_element(MainPageElms.LINK_DROPDOWN)
        page.wait_for_load_state("networkidle")
        page.wait_for_selector(DropDownPageElms.PAGE_HEADER)

    with allure.step("3. Локализация элементов страницы"):
        elms = DropDownPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        droplist = page.locator(elms.DROPLIST)
        values = page.locator(elms.VALUES)
        value_2_selected = page.locator(elms.VALUE_2_SELECTED)
        value_2_on_stock = page.locator(elms.VALUE_2_ONSTOCK)

    with allure.step("4. Проверка URL страницы"):
        assert "/dropdown" in page.url or "/custom_dropdown" in page.url, "URL не содержит ожидаемый путь ('/dropdown' или '/custom_dropdown')"

    with allure.step("5. Проверка видимости ключевых элементов"):
        assert page_header.is_visible(), "Заголовок страницы не виден — пользователь не понимает, куда попал"
        assert droplist.is_visible(), "Выпадающий список не виден — функционал выбора недоступен"
        assert values.count() == 5, f"Количество элементов в выпадающем списке не соответствует ожидаемому. Ожидалось 5, найдено: {values.count()}"

    with allure.step("6. Взаимодействие с выпадающим списком и проверка выбора"):
        # Кликаем на выпадающий список, чтобы открыть его
        user.click_element(elms.DROPLIST)

        # Проверяем наличие товара на складе и выполняем выбор, если возможно
        if value_2_on_stock.is_visible():
            user.click_element(elms.VALUE_2)
            # Ждём обновления интерфейса после выбора
            page.wait_for_selector(elms.VALUE_2_SELECTED, timeout=3000)
            assert value_2_selected.count() == 1, "Опция 2 не была выбрана — элемент выбора не активен"
        else:
            allure.attach(
                "Товар 'Опция 2' отсутствует на складе — выбор невозможен",
                name="Статус доступности товара",
                attachment_type=allure.attachment_type.TEXT
            )

    with allure.step("7. Фиксация результата (скриншот)"):
        # Используем относительный путь для переносимости теста
        screenshot_path = "./screenshots/dropdown_opt2_click_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="dropdown_opt2_click_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Добавляем детали страницы в отчёт Allure для удобства анализа
    allure.attach(
        f"URL: {page.url}\n"
        f"Заголовок: {page_header.inner_text()}\n"
        f"Количество элементов в списке: {values.count()}\n"
        f"Товар 'Опция 2' на складе: {'доступен' if value_2_on_stock.is_visible() else 'отсутствует'}",
        name="Детали страницы",
        attachment_type=allure.attachment_type.TEXT
    )