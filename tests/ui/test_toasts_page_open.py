# tests/ui/test_toasts_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.toasts_page import ToastsPage, ToastsPageElms


@allure.feature("Toasts Page")
@allure.story("Проверка навигации и базовых элементов страницы Toasts")
@allure.title("Тест: Открытие страницы Toasts и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Toasts:\n"
    "1. Переход на страницу Toasts с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка, описания и интерактивных элементов.\n"
    "4. Начальное состояние счётчика и поля длительности.\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка появления самих тостов (контейнер #toasts) вынесена в отдельный тест поведения, "
    "так как пустой контейнер может считаться невидимым браузером."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_toasts_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Toasts:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - начальные значения счётчика и поля ввода.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Toasts ---
    with allure.step("Клик по ссылке для перехода на страницу Toasts"):
        user.click_element(MainPageElms.LINK_TOASTS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Toasts"):
        elms = ToastsPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        duration_input_locator = page.locator(elms.DURATION_INPUT)
        success_toast_button_locator = page.locator(elms.SUCCESS_TOAST_BUTTON)
        error_toast_button_locator = page.locator(elms.ERROR_TOAST_BUTTON)
        info_toast_button_locator = page.locator(elms.INFO_TOAST_BUTTON)
        toast_count_locator = page.locator(elms.TOAST_COUNT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

        # Контейнер #toasts нужен только для диагностики, не для ассертов
        toasts_container_locator = page.locator(elms.TOASTS_CONTAINER)

    # --- Шаг 4: Валидация URL и видимых элементов ---
    with allure.step("Проверка корректности URL и видимости интерактивных элементов"):
        assert "/toasts" in page.url, f"Ожидался URL с '/toasts', но получен: {page.url}"

        # Проверяем только то, что реально видно пользователю сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert duration_input_locator.is_visible(), "Поле ввода длительности не найдено"
        assert success_toast_button_locator.is_visible(), "Кнопка 'Success Toast' не найдена"
        assert error_toast_button_locator.is_visible(), "Кнопка 'Error Toast' не найдена"
        assert info_toast_button_locator.is_visible(), "Кнопка 'Info Toast' не найдена"
        assert toast_count_locator.is_visible(), "Счётчик тостов не найден"
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

        # ДИАГНОСТИКА: Проверяем наличие контейнера в DOM без падения теста
        count = toasts_container_locator.count()
        is_visible = toasts_container_locator.is_visible()

        # Логируем состояние, но НЕ делаем assert is_visible()
        # Контейнер может быть пустым и скрытым до первого тоста - это нормально
        print(f"📐 Контейнер #toasts найден в DOM: {count > 0}")
        print(f"👀 Контейнер #toasts виден: {is_visible}")
        if not is_visible and count > 0:
            print("⚠️ Контейнер существует, но не виден (ожидаемое поведение для пустой страницы)")

    # --- Шаг 5: Проверка начального состояния элементов ---
    with allure.step("Проверка начального состояния элементов"):
        initial_count_text = toast_count_locator.text_content()
        assert initial_count_text == "Toasts shown: 0", f"Некорректный начальный счётчик: {initial_count_text}"

        duration_value = duration_input_locator.get_attribute("value")
        assert duration_value == "3000", f"Значение длительности по умолчанию некорректно: {duration_value}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Счётчик тостов: {initial_count_text}\n"
            f"Значение длительности: {duration_value}\n"
            f"Поле длительности: {'найдено' if duration_input_locator.is_visible() else 'не найдено'}\n"
            f"Кнопка Success: {'найдена' if success_toast_button_locator.is_visible() else 'не найдена'}\n"
            f"Кнопка Error: {'найдена' if error_toast_button_locator.is_visible() else 'не найдена'}\n"
            f"Кнопка Info: {'найдена' if info_toast_button_locator.is_visible() else 'не найдена'}\n"
            f"Контейнер #toasts в DOM: {'ДА' if count > 0 else 'НЕТ'}\n"
            f"Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки базовых элементов Toasts Page",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        screenshot_path = "./screenshots/toasts_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Toasts Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Toasts загружена корректно\n"
            "✓ URL соответствует ожидаемому (/toasts)\n"
            "✓ Заголовок, описание и кнопки видны\n"
            "✓ Счётчик тостов и поле длительности имеют корректные начальные значения\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) присутствуют\n"
            "⚠️ Контейнер #toasts (для отображения тостов) пуст и может быть скрыт — это ожидаемое поведение при открытии страницы.",
            name="Итог проверки открытия страницы Toasts",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Toasts успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {description_locator.inner_text()}")
        print(f"📊 Счётчик тостов: {initial_count_text}")
        print(f"⏱️ Длительность по умолчанию: {duration_value}")
        print(f"📸 Скриншот сохранён: {screenshot_path}")
        print("✅ Все базовые проверки пройдены")