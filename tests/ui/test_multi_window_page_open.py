# tests/ui/test_multi_window_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.multi_window_page import MultiWindowPageElms

@allure.feature("Opening a new window")
@allure.story("Базовая проверка страницы с открытием нового окна")
@allure.title("Тест: Открытие страницы New Window и валидация контента")
@allure.description(
    "Проверяет переход на страницу с ссылкой для открытия нового окна, "
    "корректность URL, видимость заголовка, ссылки и вспомогательных элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_multi_window_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу New Window через меню ---
    with allure.step("2. Переход на страницу New Window через меню"):
        # Убедитесь, что имя локатора совпадает с тем, что в MainPageElms
        user.click_element(MainPageElms.LINK_MULTIWINDOW)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = MultiWindowPageElms()

        header_locator = page.locator(elms.HEADER)
        link_locator = page.locator(elms.NEW_WINDOW_LINK)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)
        # --- Шаг 4: Валидация URL ---
        with allure.step("4. Проверка корректности URL"):
            assert "/windows" in page.url, f"Ожидался URL с '/windows', но получен: {page.url}"

        # --- Шаг 5: Проверка видимости заголовка ---
        with allure.step("5. Проверка видимости заголовка"):
            header_locator.wait_for(state="visible", timeout=10000)
            assert header_locator.is_visible(), "Заголовок 'Opening a new window' не виден"

        # --- Шаг 6: Проверка ссылки для открытия нового окна ---
        with allure.step("6. Проверка наличия и атрибутов ссылки на новое окно"):
            link_locator.wait_for(state="visible", timeout=5000)
            assert link_locator.is_visible(), "Ссылка для открытия нового окна не видна"

            # Проверяем target
            link_target = link_locator.get_attribute("target")
            assert link_target == "_blank", f"Ожидается target='_blank', но найдено: {link_target}"

            # Получаем относительный href
            relative_href = link_locator.get_attribute("href")

            # Собираем абсолютный URL
            expected_absolute_url = MainPage.url + relative_href

            assert expected_absolute_url == "https://the-internet.herokuapp.com/windows/new", \
                f"Неверный абсолютный URL у ссылки: {expected_absolute_url}"

        # --- Шаг 7: Проверка вспомогательных элементов ---
        with allure.step("7. Проверка вспомогательных элементов страницы"):
            assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
            assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
            assert footer_locator.is_visible(), "Подвал страницы не виден"

        # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
        with allure.step("8. Создание скриншота страницы"):
            screenshot_path = screenshot_dir /"new_window_page.png"
            page.screenshot(path=screenshot_path)
            allure.attach.file(
                screenshot_path,
                name="Скриншот страницы New Window",
                attachment_type=allure.attachment_type.PNG
            )

        # --- Финальный отчёт ---
        with allure.step("9. Тест завершён успешно"):
            allure.attach(
                f"URL: {page.url}\n"
                f"Заголовок: {header_locator.inner_text()}\n"
                f"Ссылка на новое окно: видна, target='_blank', href='{expected_absolute_url}'\n"
                f"Вспомогательные элементы: проверены\n"
                f"Скриншот сохранён: {screenshot_path}",
                name="Итог проверки New Window",
                attachment_type=allure.attachment_type.TEXT
            )

        # --- Отладочные принты (только для локального запуска) ---
        debug_print("✅ Страница New Window успешно загружена")
        debug_print(f"📍 URL: {page.url}")
        debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
        debug_print(f"🔗 Ссылка на новое окно: найдена, target='_blank'")
        debug_print(f"⚙️ Вспомогательные элементы: все найдены")
        debug_print(f"📸 Скриншот: {screenshot_path}")
        debug_print("✅ Все проверки пройдены")
