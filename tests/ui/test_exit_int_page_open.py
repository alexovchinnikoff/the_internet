# tests/ui/test_exit_int_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.exit_int_page import ExitIntPageElms, ExitIntPage

@allure.feature("Exit Intent Page")
@allure.story("Навигация и проверка базовой структуры страницы")
@allure.title("Тест: Открытие страницы Exit Intent и проверка контента")
def test_exit_int_page_open(page: Page, screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Открытие главной страницы ---
    with allure.step("Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Exit Intent ---
    with allure.step("Переход на страницу Exit Intent"):
        user.click_element(MainPageElms.LINK_EXITINT)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Локализация элементов страницы Exit Intent ---
    with allure.step("Локализация элементов на странице Exit Intent"):
        elms = ExitIntPageElms()
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        modal_container = page.locator(elms.MODAL_CONTAINER)
        main_content = page.locator(elms.MAIN_CONTENT)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Проверка URL ---
    with allure.step("Проверка корректности URL"):
        assert ExitIntPage.url in page.url, f"Ожидаемый URL: {ExitIntPage.url}, но получен: {page.url}"

    # --- Шаг 5: Проверка видимости базовых элементов страницы ---
    with allure.step("Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка основного контента ---
    with allure.step("Проверка наличия основного контента"):
        assert main_content.is_visible(), "Основной контент страницы не виден"

    # --- Шаг 7: Проверка футера ---
    with allure.step("Проверка видимости футера"):
        assert footer_locator.is_visible(), "Футер страницы не виден"

    # --- Шаг 8: Проверка состояния модального окна ---
    with allure.step("Проверка состояния модального окна"):
        # Проверяем, что контейнер модалки есть в DOM
        assert modal_container.count() > 0, "Контейнер модалки отсутствует в DOM"

        # Модалка должна быть скрыта при загрузке
        assert not modal_container.is_visible(), "Модалка видна сразу после загрузки"

        # Проверяем CSS-стиль (более надёжно, чем is_visible())
        style = modal_container.get_attribute("style")
        assert style in ("display:none;", "display: none;"), f"Неожиданный стиль модалки: {style}"

    # --- Шаг 9: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок виден: {header_locator.is_visible()}\n"
            f"Описание видно: {description_locator.is_visible()}\n"
            f"Основной контент виден: {main_content.is_visible()}\n"
            f"Футер виден: {footer_locator.is_visible()}\n"
            f"Модалка в DOM: {modal_container.count() > 0}\n"
            f"Модалка видна: {modal_container.is_visible()}\n"
            f"Стиль модалки: {style}",
            name="Детали проверки страницы Exit Intent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 10: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir / "exit_int_page_open.png"
        page.screenshot(path=str(screenshot_path))
        allure.attach.file(
            str(screenshot_path),
            name="Exit Intent Page Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 11: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Exit Intent загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание видны\n"
            "✓ Основной контент присутствует\n"
            "✓ Футер виден\n"
            "✓ Модалка скрыта (как ожидается)\n"
            "⚠️ Примечание: Эмуляция ухода курсора в Playwright невозможна — проверяется только структура DOM",
            name="Итог проверки открытия страницы Exit Intent",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"✅ Страница Exit Intent успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок виден: {header_locator.is_visible()}")
    debug_print(f"📝 Описание видно: {description_locator.is_visible()}")
    debug_print(f"📚 Основной контент виден: {main_content.is_visible()}")
    debug_print(f"⚖️ Футер виден: {footer_locator.is_visible()}")
    debug_print(f"\n🔍 Состояние модалки:")
    debug_print(f"   - В DOM: {modal_container.count() > 0}")
    debug_print(f"   - Видна: {modal_container.is_visible()}")
    debug_print(f"   - Стиль: {style}")
    debug_print("\n✅ Все базовые проверки пройдены")