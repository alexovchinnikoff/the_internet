# tests/ui/test_brow_perms_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.brow_perms_page import BrowPermsPageElms

@allure.feature("Browser Permissions")
@allure.story("Проверка открытия страницы Browser Permissions")
@allure.title("Тест: Открытие страницы Browser Permissions и валидация базовых элементов")
def test_brow_perms_page_open(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_BROWPERMS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = BrowPermsPageElms()

    # Проверяем заголовок страницы
    with allure.step("3. Проверка заголовка страницы"):
        header = page.locator(elms.HEADER)
        assert header.is_visible(), "Заголовок страницы не виден"
        assert header.inner_text() == "Browser Permissions", "Заголовок страницы некорректен"

    # Проверяем описание страницы
    with allure.step("4. Проверка описания страницы"):
        description = page.locator(elms.DESCRIPTION)
        assert description.is_visible(), "Описание страницы не видно"
        assert "Some features need the user's permission" in description.inner_text(), "Описание страницы некорректно"

    # Проверяем таблицу с разрешениями
    with allure.step("5. Проверка таблицы состояний разрешений"):
        table = page.locator(elms.PERMISSION_TABLE)
        assert table.is_visible(), "Таблица разрешений не видна"

        # Проверяем наличие всех строк
        rows = table.locator("tbody tr")
        assert rows.count() == 5, f"Ожидалось 5 строк, но найдено: {rows.count()}"

        # Проверяем заголовки столбцов
        headers = table.locator(elms.TABLE_HEADERS)
        expected_headers = ["Permission", "State"]
        actual_headers = headers.all_text_contents()
        assert actual_headers == expected_headers, f"Заголовки таблицы некорректны: {actual_headers}"

    # Проверяем элементы управления
    with allure.step("6. Проверка кнопок управления"):
        # Уведомления
        assert page.locator(elms.BUTTON_NOTIF).is_visible(), "Кнопка запроса уведомлений не видна"

        # Буфер обмена
        assert page.locator(elms.FIELD).is_visible(), "Поле ввода буфера обмена не видно"
        assert page.locator(elms.BUTTON_COPY).is_visible(), "Кнопка копирования не видна"
        assert page.locator(elms.BUTTON_PASTE).is_visible(), "Кнопка вставки не видна"

        # Камера
        assert page.locator(elms.BUTTON_CAMERA_ON).is_visible(), "Кнопка включения камеры не видна"
        assert page.locator(elms.BUTTON_CAMERA_OFF).is_visible(), "Кнопка выключения камеры не видна"

    # Проверяем секции страницы
    with allure.step("7. Проверка структурных секций страницы"):
        assert page.locator(elms.NOTIFICATIONS_SECTION).is_visible(), "Секция уведомлений не видна"
        assert page.locator(elms.CLIPBOARD_SECTION).is_visible(), "Секция буфера обмена не видна"
        assert page.locator(elms.CAMERA_SECTION).is_visible(), "Секция камеры не видна"

    # Проверяем начальные состояния разрешений
    with allure.step("8. Проверка начальных состояний разрешений"):
        permission_states = {}
        for perm_locator in [
            elms.GEOLOCATION_STATE,
            elms.NOTIFICATIONS_STATE,
            elms.CAMERA_STATE,
            elms.MICROPHONE_STATE,
            elms.CLIPBOARD_READ_STATE
        ]:
            state_element = page.locator(perm_locator)
            assert state_element.is_visible(), f"Элемент состояния разрешения не виден: {perm_locator}"
            permission_states[perm_locator.split('/')[-1]] = state_element.inner_text()

        allure.attach(
            f"Начальные состояния разрешений:\n{permission_states}\n",
            name="Состояния разрешений при загрузке",
            attachment_type=allure.attachment_type.TEXT
        )

    # Фиксация результата
    allure.attach(
        f"Заголовок: {header.inner_text()}\n"
        f"Количество строк в таблице: {rows.count()}\n"
        f"Заголовки столбцов: {actual_headers}\n"
        f"Все основные элементы управления видны\n"
        f"Состояния разрешений: {permission_states}\n",
        name="Детали проверки страницы",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/brow_perms_page.png")
    allure.attach.file(
        "./screenshots/brow_perms_page.png",
        name="Скриншот страницы Browser Permissions",
        attachment_type=allure.attachment_type.PNG
    )
