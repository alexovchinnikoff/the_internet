# tests/ui/test_vis_diff_page_open.py
import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPageElms

@allure.feature("Visual Differences — Полный тест")
@allure.story("Полная проверка открытия страницы Visual Differences")
@allure.title("Тест: Полный чек открытия страницы Visual Differences с скриншотом")
@allure.description(
    "Полный тест открытия страницы Visual Differences, включая:\n"
    "1. Навигацию.\n"
    "2. Проверку URL.\n"
    "3. Проверку всех базовых элементов.\n"
    "4. Проверку базового состояния.\n"
    "5. Фиксацию результатов и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_vis_diff_page_open(page: Page):
    user = User(page)

    # Шаг 1: Переход на главную страницу
    with allure.step("Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # Шаг 2: Переход на страницу Visual Differences
    with allure.step("Переход на страницу Visual Differences"):
        user.click_element(MainPageElms.LINK_VISDIFF)
        page.wait_for_load_state("networkidle")

    # Шаг 3: Инициализация локаторов
    with allure.step("Локализация элементов страницы"):
        elms = VisDiffPageElms()
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        card_locator = page.locator(elms.CARD)
        active_changes_locator = page.locator(elms.ACTIVE_CHANGES)
        card_logo_locator = page.locator(elms.CARD_LOGO)
        card_title_locator = page.locator(elms.CARD_TITLE)
        card_text_locator = page.locator(elms.CARD_TEXT)
        email_label_locator = page.locator(elms.EMAIL_LABEL)
        email_input_locator = page.locator(elms.EMAIL_INPUT)
        card_button_locator = page.locator(elms.CARD_BUTTON)

    # Шаг 4: Проверка URL и базовых элементов
    with allure.step("Проверка URL и базовых элементов"):
        assert "/visual_diff" in page.url, f"Ожидался URL с '/visual_diff', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок не виден"
        assert description_locator.is_visible(), "Описание не видно"
        assert card_locator.is_visible(), "Карточка не видна"

    # Шаг 5: Проверка видимости элементов карточки
    with allure.step("Проверка видимости элементов карточки"):
        assert card_logo_locator.is_visible(), "Логотип карточки не виден"
        assert card_title_locator.is_visible(), "Заголовок карточки не виден"
        assert card_text_locator.is_visible(), "Текст карточки не виден"
        assert email_label_locator.is_visible(), "Метка email не видна"
        assert email_input_locator.is_visible(), "Поле ввода email не видно"
        assert card_button_locator.is_visible(), "Кнопка карточки не видна"

    # Шаг 6: Проверка базового состояния
    with allure.step("Проверка базового состояния (отсутствие активных изменений)"):
        active_changes_text = active_changes_locator.text_content()
        is_no_changes = (
            "none" in active_changes_text.lower() or
            "no active" in active_changes_text.lower() or
            "no changes" in active_changes_text.lower()
        )
        assert is_no_changes, f"Ожидалось отсутствие активных изменений, но получено: {active_changes_text}"

    # Шаг 7: Создание скриншота
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/vis_diff_page_full.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Visual Differences",
            attachment_type=allure.attachment_type.PNG
        )

    # Фиксация результата
    with allure.step("Фиксация полного успешного открытия"):
        allure.attach(
            "✓ Страница загружена корректно\n"
            f"✓ URL: {page.url}\n"
            f"✓ Заголовок: {header_locator.inner_text()}\n"
            f"✓ Описание: {description_locator.inner_text()}\n"
            f"✓ Статус изменений: {active_changes_text}\n"
            "✓ Скриншот создан",
            name="Полный результат теста",
            attachment_type=allure.attachment_type.TEXT
        )
    # В CI/CD эти сообщения подавляются.
    if not os.environ.get('CI'):
    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
        print(f"\n✅ Страница Visual Differences успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
        print(f"📝 Описание страницы: {description_locator.inner_text()}")
        print(f"🔄 Статус активных изменений: {active_changes_text}")
        print("⏳ Все проверки завершены успешно")
        print(f"📸 Скриншот сохранён как: {screenshot_path}")