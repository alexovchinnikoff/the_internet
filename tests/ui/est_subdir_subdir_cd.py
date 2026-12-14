# tests/ui/test_subdir_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.subdir_page import SubdirPageElms


@allure.feature("Subdirectories")
@allure.story("Проверка навигации по поддиректориям")
@allure.title("Тест: Навигация по поддиректориям и валидация контента")
@allure.description(
    "Проверяет переход на страницу поддиректорий, наличие ключевых элементов, "
    "корректность ссылок и успешность переходов по ним."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_subdir_page_open(page: Page):
    """
    Полный сценарий проверки страницы поддиректорий:
    - Переход с главной страницы.
    - Валидация URL и контента.
    - Проверка наличия ссылок.
    - Тестирование переходов по ссылкам.
    - Фиксация результатов в Allure.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу поддиректорий ---
    with allure.step("2. Переход на страницу поддиректорий"):
        # ИСПРАВЛЕНО: Название шага соответствует действию
        user.click_element(MainPageElms.LINK_SUBDIR)
        user.wait_sec(1)

    # --- Шаг 3: Инициализация локаторов и базовая валидация элементов ---
    with allure.step("3. Локализация и проверка ключевых элементов страницы"):
        elms = SubdirPageElms()

        # Получаем локаторы для удобства
        header_locator = page.locator(elms.HEADER)
        location_label_locator = page.locator(elms.CURRENT_LOCATION_LABEL)
        location_path_locator = page.locator(elms.CURRENT_LOCATION_PATH)
        subdir_list_locator = page.locator(elms.SUBDIR_LIST)

        # Проверяем видимость основных блоков
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert location_label_locator.is_visible(), "Метка текущего местоположения не видна"
        assert location_path_locator.is_visible(), "Путь текущего местоположения не виден"
        assert subdir_list_locator.is_visible(), "Список поддиректорий не виден"

        # Сохраняем текст для отчета
        header_text = header_locator.inner_text().strip()
        current_path_text = location_path_locator.inner_text().strip()

        allure.attach(
            f"Заголовок: '{header_text}'\n"
            f"Текущий путь: '{current_path_text}'",
            name="Контент основных элементов",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 4: Проверка ссылок на поддиректории ---
    with allure.step("4. Проверка наличия и корректности ссылок на поддиректории"):
        elms = SubdirPageElms()

        link_one = page.locator(elms.SUBDIR_ONE_LINK)
        link_two = page.locator(elms.SUBDIR_TWO_LINK)
        path_one = page.locator(elms.SUBDIR_ONE_PATH)
        path_two = page.locator(elms.SUBDIR_TWO_PATH)

        assert link_one.is_visible(), "Ссылка на /subdirectories/one не видна"
        assert link_two.is_visible(), "Ссылка на /subdirectories/two не видна"
        assert path_one.is_visible(), "Текст пути /subdirectories/one не виден"
        assert path_two.is_visible(), "Текст пути /subdirectories/two не виден"

        # Проверка href атрибутов (если они есть в локаторах как атрибуты)
        # Если локаторы - это просто текст, то проверяем видимость текста
        allure.attach(
            f"Ссылка 1: {link_one.inner_text()}\n"
            f"Ссылка 2: {link_two.inner_text()}",
            name="Список ссылок",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Сценарий перехода по первой ссылке ---
    with allure.step("5. Переход по ссылке на первую поддиректорию (/subdirectories/one)"):
        elms = SubdirPageElms()
        user.click_element(elms.SUBDIR_ONE_LINK)
        page.wait_for_load_state("networkidle")

        assert "/subdirectories/one" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/subdirectories/one', получен: {page.url}"

        # Возврат назад
        page.go_back()
        page.wait_for_load_state("networkidle")

    # --- Шаг 6: Сценарий перехода по второй ссылке ---
    with allure.step("6. Переход по ссылке на вторую поддиректорию (/subdirectories/two)"):
        elms = SubdirPageElms()
        user.click_element(elms.SUBDIR_TWO_LINK)
        page.wait_for_load_state("networkidle")

        assert "/subdirectories/two" in page.url, f"Переход не выполнен корректно. Ожидался URL с '/subdirectories/two', получен: {page.url}"

        # Возврат назад
        page.go_back()
        page.wait_for_load_state("networkidle")

    # --- Шаг 7: Финальная валидация состояния после возвратов ---
    with allure.step("7. Финальная проверка URL и состояния страницы"):
        elms = SubdirPageElms()
        header_locator = page.locator(elms.HEADER)

        # ИСПРАВЛЕНО: Проверяем правильный URL для этой страницы, а не /abtest
        assert "/subdirectories" in page.url or "/subdirectories/" in page.url, f"Неверный URL после возвратов: {page.url}"

        assert header_locator.is_visible(), "После возвратов заголовок страницы исчез"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/subdir_page.png"
        page.screenshot(path=screenshot_path)

        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы поддиректорий",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчет об успехе ---
    with allure.step("Тест завершён успешно"):
        allure.attach(
            "✓ Страница поддиректорий загружена\n"
            "✓ Все ключевые элементы (заголовок, пути, список) видны\n"
            "✓ Ссылки на поддиректории присутствуют\n"
            "✓ Переходы по ссылкам и возврат назад работают корректно\n"
            "✓ Итоговый URL соответствует ожидаемому",
            name="Итог проверки",
            attachment_type=allure.attachment_type.TEXT
        )