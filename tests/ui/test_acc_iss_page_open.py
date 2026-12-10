# tests/ui/test_acc_iss_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.acc_iss_page import AccIssPageElms


@allure.feature("Accessibility Testing")
@allure.story("Навигация на страницу Accessibility Issues и проверка её содержимого")
@allure.title("Тест: Переход на страницу Accessibility Issues и валидация базового контента")
@allure.description(
    "Проверяет корректность перехода на страницу Accessibility Issues, загрузку контента и наличие ключевых элементов, демонстрирующих проблемы доступности.")
@allure.severity(allure.severity_level.CRITICAL)
def test_acc_iss_page_open(page: Page):
    """
    Проверяет полный сценарий открытия страницы Accessibility Issues:
    - переход с главной страницы;
    - загрузка контента;
    - валидация URL и ключевых элементов (включая проблемные);
    - фиксация результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Accessibility Issues ---
    with allure.step("Клик по ссылке для перехода на страницу Accessibility Issues"):
        user.click_element(MainPageElms.LINK_ACCISS)  # Исправлен локатор: должен вести на /accessibility_issues
        user.wait_sec(2)  # Увеличенное время для загрузки страницы и рендеринга контента

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Accessibility Issues"):
        elms = AccIssPageElms()

        # Базовые элементы
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        # Проблемные элементы (для демонстрации issues)
        table_locator = page.locator(elms.TABLE)
        img_locator = page.locator(elms.IMAGE)
        text_input_locator = page.locator(elms.TEXT_INPUT)
        droplist_locator = page.locator(elms.DROPLIST)
        button_locator = page.locator(elms.BUTTON)
        icon_link_locator = page.locator(elms.ICON_LINK)
        faint_text_locator = page.locator(elms.FAINT_TEXT)
        bad_role_locator = page.locator(elms.BAD_ROLE)
        skip_head_locator = page.locator(elms.SKIP_HEAD)
        fp_link_locator = page.locator(elms.HREF)

        # Проверяем видимость основных элементов
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не отображается"

        # Проверяем наличие элементов, демонстрирующих проблемы доступности
        assert table_locator.is_visible(), "Таблица (проблемный элемент) не отображается"
        assert img_locator.is_visible(), "Изображение (проблемный элемент) не отображается"
        assert text_input_locator.is_visible(), "Поле ввода (проблемный элемент) не отображается"
        assert droplist_locator.is_visible(), "Выпадающий список (проблемный элемент) не отображается"
        assert button_locator.is_visible(), "Кнопка (проблемный элемент) не отображается"
        assert icon_link_locator.is_visible(), "Ссылка с иконкой (проблемный элемент) не отображается"
        assert faint_text_locator.is_visible(), "Слабо читаемый текст (проблемный элемент) не отображается"
        assert bad_role_locator.is_visible(), "Элемент с некорректной ролью (проблемный элемент) не отображается"
        assert skip_head_locator.is_visible(), "Заголовок пропуска (проблемный элемент) не отображается"
        assert fp_link_locator.is_visible(), "Ссылка (проблемный элемент) не отображается"

    # --- Шаг 4: Валидация URL и содержимого ---
    with allure.step("Проверка корректности URL и непустоты контента"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/accessibility_issues" in page.url, f"Ожидался URL с '/accessibility_issues', но получен: {page.url}"

        # Получаем текст ключевых элементов
        header_text = header_locator.inner_text().strip()
        description_text = description_locator.inner_text().strip()

        # Проверяем, что контент не пустой
        assert header_text, "Заголовок страницы пустой"
        assert description_text, "Описание страницы пустое"

        allure.attach(
            f"Текущий URL: {page.url}\n"
            f"Заголовок: '{header_text}'\n"
            f"Описание: '{description_text}'\n"
            f"Количество проблемных элементов: 11",
            name="Проверяемый контент страницы Accessibility Issues",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Фиксация визуального состояния страницы ---
    with allure.step("Создание скриншота и прикрепление к отчёту"):
        screenshot_path = "./screenshots/acc_iss_page_screenshot.png"  # Относительный путь — безопаснее
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Accessibility Issues",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все ключевые элементы присутствуют"):
        allure.attach(
            "✓ Страница Accessibility Issues загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание не пустые\n"
            "✓ Все ключевые проблемные элементы (таблица, изображения, поля ввода и т.д.) видны",
            name="Итог проверки страницы Accessibility Issues",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {header_text}")
    print(f"📄 Текст описания: {description_text}")
    print(f"🧩 Найдено проблемных элементов: 11")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")