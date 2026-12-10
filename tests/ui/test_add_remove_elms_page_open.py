# tests/ui/test_add_remove_elms_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.add_remove_page import AddRemovePageElms

@allure.feature("Управление элементами интерфейса")
@allure.story("Навигация на страницу Add/Remove Elements и проверка начального состояния")
@allure.title("Тест: Открытие страницы Add/Remove Elements и валидация базового состояния")
@allure.description(
    "Проверяет полный сценарий открытия страницы Add/Remove Elements:\n"
    "1. Переход с главной страницы.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка.\n"
    "4. Наличие кнопки 'Add Element'.\n"
    "5. Отсутствие кнопок 'Delete' на старте.\n"
    "6. Фиксация состояния в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_add_remove_elms_page_open(page: Page):
    """
    Проверяет открытие страницы Add/Remove Elements:
    - навигацию с главной страницы;
    - загрузку контента;
    - валидацию URL и ключевых элементов;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Add/Remove Elements ---
    with allure.step("Клик по ссылке для перехода на страницу Add/Remove Elements"):
        user.click_element(MainPageElms.LINK_ADDREMOVEELMS)
        user.wait_sec(2)  # Увеличенное время для загрузки страницы

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Add/Remove Elements"):
        elms = AddRemovePageElms()
        page_header = page.locator(elms.HEADER)
        add_button = page.locator(elms.ADD_BUTTON)
        delete_buttons = page.locator(elms.DELETE_BUTTONS)

        # Проверяем видимость основных элементов
        assert page_header.is_visible(), "Заголовок страницы не отображается"
        assert add_button.is_visible(), "Кнопка 'Add Element' не видна"

    # --- Шаг 4: Валидация URL и начального состояния ---
    with allure.step("Проверка корректности URL и начального состояния страницы"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/add_remove_elements" in page.url, f"Ожидался URL с '/add_remove_elements', но получен: {page.url}"

        # Проверяем количество элементов
        add_count = add_button.count()
        delete_count = delete_buttons.count()

        assert add_count == 1, f"Количество кнопок 'Add Element' не соответствует ожидаемому (1), найдено: {add_count}"
        assert delete_count == 0, f"На старте не должно быть кнопок удаления, найдено: {delete_count}"

        header_text = page_header.inner_text().strip()

        allure.attach(
            f"Текущий URL: {page.url}\n"
            f"Заголовок: '{header_text}'\n"
            f"Кнопок Add: {add_count}\n"
            f"Кнопок Delete: {delete_count}\n"
            f"Состояние: начальный экран без добавленных элементов",
            name="Начальное состояние страницы Add/Remove Elements",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Фиксация визуального состояния страницы ---
    with allure.step("Создание скриншота и прикрепление к отчёту"):
        screenshot_path = "./screenshots/add_remove_elms_page_screenshot.png"  # Относительный путь — безопаснее
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Add/Remove Elements (начальное состояние)",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: начальное состояние страницы корректно"):
        allure.attach(
            "✓ Страница Add/Remove Elements загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок виден\n"
            "✓ Кнопка 'Add Element' присутствует (1 шт.)\n"
            "✓ Кнопок удаления нет (0 шт.) — как и ожидается на старте",
            name="Итог проверки начального состояния",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {header_text}")
    print(f"📄 Количество кнопок Add: {add_count}")
    print(f"📄 Количество кнопок Delete: {delete_count}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")