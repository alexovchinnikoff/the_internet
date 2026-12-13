# tests/ui/test_wysiwyg_ed_page_open.py
# tests/ui/test_vis_diff_page_basic.py
import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPageElms

@allure.feature("Visual Differences — Базовый сценарий")
@allure.story("Навигация на страницу Visual Differences и проверка базовых элементов")
@allure.title("Тест: Базовый переход и проверка элементов страницы Visual Differences")
@allure.description(
    "Проверяет базовый сценарий работы со страницей Visual Differences:\n"
    "1. Переход на страницу Visual Differences.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка и описания.\n"
    "4. Видимость основных элементов карточки.\n"
    "5. Базовое состояние (отсутствие активных изменений).\n"
    "6. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_vis_diff_page_basic(page: Page):
    """
    Проверяет базовый сценарий открытия страницы Visual Differences:
    - навигацию с главной страницы;
    - загрузку страницы и видимость базовых элементов;
    - корректность URL;
    - базовое состояние карточки (baseline);
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Visual Differences ---
    with allure.step("Клик по ссылке для перехода на страницу Visual Differences"):
        user.click_element(MainPageElms.LINK_VISDIFF)
        page.wait_for_load_state("networkidle")  # Ждём полной загрузки страницы

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Visual Differences"):
        elms = VisDiffPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        card_locator = page.locator(elms.CARD)
        active_changes_locator = page.locator(elms.ACTIVE_CHANGES)

    # --- Шаг 4: Валидация URL ---
    with allure.step("Проверка корректности URL"):
        assert "/visual_diff" in page.url, f"Ожидался URL с '/visual_diff', но получен: {page.url}"

    # --- Шаг 5: Проверка базовых элементов страницы ---
    with allure.step("Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка видимости основных элементов карточки ---
    with allure.step("Проверка видимости основных элементов карточки"):
        assert card_locator.is_visible(), "Карточка не видна"
        assert page.locator(elms.CARD_LOGO).is_visible(), "Логотип карточки не виден"
        assert page.locator(elms.CARD_TITLE).is_visible(), "Заголовок карточки не виден"
        assert page.locator(elms.CARD_TEXT).is_visible(), "Текст карточки не виден"
        assert page.locator(elms.EMAIL_LABEL).is_visible(), "Метка email не видна"
        assert page.locator(elms.EMAIL_INPUT).is_visible(), "Поле ввода email не видно"
        assert page.locator(elms.CARD_BUTTON).is_visible(), "Кнопка карточки не видна"

    # --- Шаг 7: Проверка базового состояния (baseline) ---
    with allure.step("Проверка базового состояния карточки (отсутствие активных изменений)"):
        active_changes_text = active_changes_locator.text_content()

        # Проверяем, что текст указывает на отсутствие изменений
        is_no_changes = (
            "none" in active_changes_text.lower() or
            "no active" in active_changes_text.lower() or
            "no changes" in active_changes_text.lower()
        )

        assert is_no_changes, f"Ожидалось отсутствие активных изменений, но получено: {active_changes_text}"
    # --- Шаг 8: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов базовой проверки Visual Differences"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Карточка и её элементы видны: ✓\n"
            f"Базовое состояние (baseline) подтверждено: ✓\n"
            f"Активных изменений нет: ✓",
            name="Детали базовой проверки Visual Differences",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 9: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/vis_diff_page_basic.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Visual Differences (базовая проверка)",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Visual Differences загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание видны\n"
            "✓ Карточка и её элементы видны\n"
            "✓ Базовое состояние (baseline) подтверждено\n"
            "✓ Активных изменений нет",
            name="Итог базовой проверки Visual Differences",
            attachment_type=allure.attachment_type.TEXT
        )
    # В CI/CD эти сообщения подавляются.
    if not os.environ.get('CI'):
    # --- Отладочные принты (только для локального запуска) ---
        print(f"\n✅ Страница Visual Differences успешно загружена")
        print(f"📍 Текущий URL: {page.url}")
        print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
        print(f"📝 Описание страницы: {description_locator.inner_text()}")
        print(f"🔄 Базовое состояние: {active_changes_text}")
        print("⏳ Базовые проверки завершены успешно")
        print(f"📸 Скриншот сохранён как '{screenshot_path}'")