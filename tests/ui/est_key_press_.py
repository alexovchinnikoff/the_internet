# tests/ui/test_key_press_page_open.py
import allure
import os
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.key_press_page import KeyPressPageElms, KeyPressPage


@allure.feature("Key Presses")
@allure.story("Базовая проверка страницы Key Presses и обработка нажатий клавиш")
@allure.title("Тест: Открытие страницы Key Presses, проверка контента и эмуляция нажатий клавиш")
@allure.description(
    "Проверяет переход на страницу Key Presses через меню, корректность URL, "
    "наличие ключевых элементов в DOM, начальное состояние формы и базовую работу с клавиатурой."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_key_press_page_open(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Key Presses через меню ---
    with allure.step("2. Переход на страницу Key Presses через меню"):
        user.click_element(MainPageElms.LINK_KEYPRESS)
        user.wait_sec(2)

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = KeyPressPageElms()

        header_locator = page.locator(elms.HEADER)
        input_field_locator = page.locator(elms.INPUT_FIELD)
        result_log_locator = page.locator(elms.RESULT_LOG)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert KeyPressPage.url in page.url, f"Ожидался URL: {KeyPressPage.url}, но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка страницы"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Key Presses' не виден"

    # --- Шаг 6: Проверка основных элементов формы (без требования видимости лога сразу) ---
    with allure.step("6. Проверка наличия и начального состояния элементов формы"):
        # Поле ввода должно быть видимым сразу
        input_field_locator.wait_for(state="visible", timeout=3000)
        assert input_field_locator.is_visible(), "Поле ввода не видно"

        # Лог должен существовать в DOM, но может быть скрыт до взаимодействия
        assert result_log_locator.count() > 0, "Элемент лога результатов не найден в DOM"

        # Проверяем, что лог пуст в начале
        log_text = result_log_locator.inner_text()
        assert log_text == "", f"Поле результата не должно содержать текста до нажатия: '{log_text}'"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Сценарий — нажатие клавиши 'a' ---
    with allure.step("8. Сценарий 1: Нажатие клавиши 'a'"):
        input_field_locator.click()
        input_field_locator.press("a")

        # ТЕПЕРЬ ждём, пока лог станет видимым (он должен появиться после нажатия)
        result_log_locator.wait_for(state="visible", timeout=5000)

        current_text = result_log_locator.inner_text()
        assert "You entered: a" in current_text, f"Ожидалось 'You entered: a', но получено: {current_text}"

    # --- Шаг 9: Сценарий — нажатие Enter ---
    with allure.step("9. Сценарий 2: Нажатие клавиши Enter"):
        input_field_locator.click()
        input_field_locator.press("Enter")

        # Лог уже должен быть видимым, но можно явно подождать обновления текста
        result_log_locator.wait_for(state="visible", timeout=5000)

        current_text = result_log_locator.inner_text()
        assert "You entered:" in current_text, f"Ожидался текст про Enter, но получено: {current_text}"

    # --- Шаг 10: Сценарий — ввод и очистка текста ---
    with allure.step("10. Сценарий 3: Ввод текста и очистка поля"):
        input_field_locator.fill("Test")
        input_field_locator.clear()
        assert input_field_locator.input_value() == "", "Поле не очистилось после clear()"

    # --- Шаг 11: Фиксация визуального состояния (Скриншот) ---
    with allure.step("11. Создание скриншота страницы"):
        screenshot_path = "./screenshots/key_press_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Key Presses",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 12: Финальный отчёт в Allure ---
    with allure.step("12. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Последний текст в логе: '{current_text}'\n"
            f"Поле ввода очищено: ✅\n"
            f"Вспомогательные элементы: все найдены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Key Presses Page",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print("\n" + "=" * 60)
        print("✅ Страница Key Presses успешно загружена и проверена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Лог после тестов: '{current_text}'")
        print(f"🔤 Поле ввода очищено: {input_field_locator.input_value() == ''}")
        print(f"👀 Вспомогательные элементы: все видны")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")
        print("=" * 60 + "\n")