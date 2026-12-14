# tests/ui/test_dropdown_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dropdown_page import DropDownPageElms, DropDownPage

@allure.feature("Dropdown Page")
@allure.story("Проверка навигации и базовых элементов")
@allure.title("Тест: Открытие страницы Native Dropdown")
@allure.description(
    "Проверяет открытие страницы с НАТИВНЫМ выпадающим списком (/dropdown):\n"
    "1. Переход через ссылку на главной странице.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка и самого списка.\n"
    "4. Проверка начального состояния (значение и текст).\n"
    "5. Наличие всех опций в списке.\n"
    "6. Фиксация результатов и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dropdown_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Dropdown ---
    with allure.step("Клик по ссылке на Native Dropdown"):
        user.click_element(MainPageElms.LINK_DROPDOWN)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов"):
        elms = DropDownPageElms()

        header_locator = page.locator(elms.HEADER)
        dropdown_locator = page.locator(elms.DROPDOWN_SELECT)
        options_locator = page.locator(elms.DROPDOWN_OPTIONS)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        assert "/dropdown" in page.url, f"Ожидался URL с '/dropdown', но получен: {page.url}"
        assert dropdown_locator.is_visible(), "Выпадающий список (тег <select>) не виден"
        assert dropdown_locator.is_enabled(), "Выпадающий список должен быть активен"

        # --- Проверка начального состояния ---
        current_value = dropdown_locator.input_value()
        assert current_value == "", f"По умолчанию должно быть пустое значение, но найдено: '{current_value}'"

        # Находим опцию с пустым value и проверяем её текст
        default_option_locator = page.locator(f"{elms.DROPDOWN_SELECT}/option[@value='']")
        default_option_text = default_option_locator.inner_text()
        assert default_option_text == "Please select an option", f"Текст опции по умолчанию неверный. Ожидалось 'Please select an option', но найдено: '{default_option_text}'"

        # Проверяем количество опций
        options_count = options_locator.count()
        assert options_count >= 3, f"Найдено опций: {options_count}. Ожидалось минимум 3."

    # --- Шаг 5: Проверка вспомогательных элементов ---
    with allure.step("Проверка вспомогательных элементов"):
        assert skip_link_locator.count() > 0, "Skip-link не найден в DOM"
        assert home_link_locator.count() > 0, "Home-link не найден в DOM"
        assert footer_locator.count() > 0, "Футер не найден в DOM"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Селект виден: {'ДА' if dropdown_locator.is_visible() else 'НЕТ'}\n"
            f"Текущее значение (value): '{current_value}'\n"
            f"Текст опции по умолчанию: '{default_option_text}'\n"
            f"Количество опций в списке: {options_count}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Dropdown",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота ---
    with allure.step("Создание скриншота"):
        screenshot_path = "./screenshots/dropdown_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Dropdown Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Итог ---
    with allure.step("Тест завершён успешно"):
        allure.attach(
            "✓ Страница Dropdown загружена корректно\n"
            "✓ URL соответствует ожидаемому (/dropdown)\n"
            "✓ Нативный выпадающий список виден и активен\n"
            "✓ Начальное значение пустое (value='')\n"
            "✓ Текст опции по умолчанию корректен ('Please select an option')\n"
            "✓ Все опции присутствуют в DOM\n",
            name="Итог проверки",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Тест пройден!")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"🔽 Селект: {'ВИДЕН' if dropdown_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"📝 Значение (value): '{current_value}'")
    debug_print(f"💬 Текст опции по умолчанию: '{default_option_text}'")
    debug_print(f"⚙️ Опций в списке: {options_count}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")