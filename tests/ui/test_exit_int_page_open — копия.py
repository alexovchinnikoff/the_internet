# tests/ui/test_exit_int_page_open.py
import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.exit_int_page import ExitIntPageElms, ExitIntPage

@allure.feature("Exit Intent Page")
@allure.story("Проверка навигации и базовых элементов страницы Exit Intent")
@allure.title("Тест: Открытие страницы Exit Intent и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Exit Intent:\n"
    "1. Переход на страницу Exit Intent с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Наличие элементов модального окна в DOM (изначально скрытых).\n"
    "5. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка появления и закрытия модального окна вынесена в отдельный тест."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_exit_int_page_open(page: Page):
    """
    Проверяет открытие страницы Exit Intent:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие элементов модального окна в DOM в скрытом состоянии.

    Проверка появления модального окна при уходе курсора и его закрытия
    вынесена в отдельный тест, так как требует специфической эмуляции событий мыши.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Exit Intent ---
    with allure.step("Клик по ссылке для перехода на страницу Exit Intent"):
        user.click_element(MainPageElms.LINK_EXITINT)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Exit Intent"):
        elms = ExitIntPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        main_content_locator = page.locator(elms.MAIN_CONTENT)
        modal_container_locator = page.locator(elms.MODAL_CONTAINER)
        page_footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        assert "/exit_intent" in page.url, f"Ожидался URL с '/exit_intent', но получен: {page.url}"

        # Проверяем видимость базовых элементов, которые пользователь видит сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert main_content_locator.is_visible(), "Основной контент страницы не виден"
        assert page_footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Проверка структуры модального окна (без активации) ---
    with allure.step("Проверка наличия элементов модального окна в DOM"):
        # Проверяем, что контейнер модалки существует в DOM
        assert modal_container_locator.count() > 0, "Контейнер модального окна не найден в DOM"

        # Проверяем, что модалка изначально скрыта
        is_modal_visible = modal_container_locator.is_visible()
        assert not is_modal_visible, "Модальное окно не должно быть видно сразу после загрузки страницы"

        # Получаем CSS-стили для дополнительной проверки
        modal_style = modal_container_locator.get_attribute("style") or ""
        print(f"🔍 CSS стили модалки: '{modal_style}'")

        # Проверяем, что стиль содержит 'display: none' (в разных вариантах записи)
        display_none_patterns = [
            "display: none",
            "display:none",
            "none",
        ]
        is_hidden = any(pattern in modal_style.lower() for pattern in display_none_patterns)
        assert is_hidden, f"Модалка должна быть скрыта (display: none), но стили: '{modal_style}'"

        # Дополнительно проверяем наличие ключевых элементов внутри модалки (они должны быть в DOM)
        modal_title_locator = page.locator(elms.MODAL_TITLE)
        modal_close_btn_locator = page.locator(elms.MODAL_CLOSE_BTN)

        assert modal_title_locator.count() > 0, "Заголовок модалки не найден в DOM"
        assert modal_close_btn_locator.count() > 0, "Кнопка закрытия модалки не найдена в DOM"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Контейнер модалки в DOM: {'ДА' if modal_container_locator.count() > 0 else 'НЕТ'}\n"
            f"Модалка видна: {'НЕТ' if not is_modal_visible else 'ДА'}\n"
            f"CSS стили модалки: {modal_style}\n"
            f"Заголовок модалки в DOM: {'ДА' if modal_title_locator.count() > 0 else 'НЕТ'}\n"
            f"Кнопка закрытия в DOM: {'ДА' if modal_close_btn_locator.count() > 0 else 'НЕТ'}\n"
            f"Основной контент виден: {'ДА' if main_content_locator.is_visible() else 'НЕТ'}\n"
            f"Футер виден: {'ДА' if page_footer_locator.is_visible() else 'НЕТ'}",
            name="Детали проверки базовых элементов Exit Intent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/exit_int_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Exit Intent Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Exit Intent загружена корректно\n"
            "✓ URL соответствует ожидаемому (/exit_intent)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Основной контент и футер присутствуют\n"
            "✓ Контейнер модального окна найден в DOM\n"
            "✓ Модалка изначально скрыта (display: none)\n"
            "✓ Ключевые элементы модалки (заголовок, кнопка закрытия) присутствуют в DOM\n"
            "⚠️ Проверка появления и закрытия модалки вынесена в отдельный тест",
            name="Итог проверки открытия страницы Exit Intent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print(f"\n✅ Страница Exit Intent успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
        print(f"🎭 Контейнер модалки: {'В DOM' if modal_container_locator.count() > 0 else 'НЕ В DOM'}")
        print(f"👀 Модалка видна: {not is_modal_visible} (ожидаемо скрыта)")
        print(f"🎨 CSS стили модалки: '{modal_style}'")
        print(f"📜 Заголовок модалки: {'В DOM' if modal_title_locator.count() > 0 else 'НЕ В DOM'}")
        print(f"🚪 Кнопка закрытия: {'В DOM' if modal_close_btn_locator.count() > 0 else 'НЕ В DOM'}")
        print(f"📖 Основной контент: {'ВИДЕН' if main_content_locator.is_visible() else 'НЕ ВИДЕН'}")
        print(f"⛰️ Футер: {'ВИДЕН' if page_footer_locator.is_visible() else 'НЕ ВИДЕН'}")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все базовые проверки пройдены")