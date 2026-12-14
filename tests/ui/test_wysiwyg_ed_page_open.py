# tests/ui/test_wysiwyg_ed_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPage, WysiwygEdPageElms

@allure.feature("WYSIWYG Editor Page")
@allure.story("Навигация на страницу WYSIWYG Editor и проверка базовых элементов")
@allure.title("Тест: Открытие страницы WYSIWYG Editor и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы WYSIWYG Editor:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка страницы.\n"
    "4. Наличие текстового поля (основы редактора) — даже если оно скрыто.\n"
    "5. Наличие и видимость iframe, в котором рендерится TinyMCE.\n"
    "6. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: исходное textarea намеренно скрыто (display: none) движком TinyMCE.\n"
    "Проверка интерактивного поведения (работа с содержимым редактора) вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_page_open(page: Page, screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 2: Переход на страницу WYSIWYG Editor ---
    with allure.step("Клик по ссылке для перехода на страницу WYSIWYG Editor"):
        user.click_element(MainPageElms.LINK_WYSIWYG)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы WYSIWYG Editor"):
        elms = WysiwygEdPageElms()

        header_locator = page.locator(elms.HEADER)
        textarea_locator = page.locator(elms.EDITOR_TEXTAREA)
        iframe_locator = page.locator(elms.EDITOR_IFRAME)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("Проверка корректности URL"):
        assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка страницы ---
    with allure.step("Проверка видимости заголовка страницы"):
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

    # --- Шаг 6: Проверка наличия текстового поля редактора ---
    with allure.step("Проверка наличия текстового поля (основы редактора)"):
        assert textarea_locator.count() > 0, "Текстовое поле редактора отсутствует в DOM"
        # ВАЖНО: Не проверяем is_visible() для textarea, так как TinyMCE скрывает его (display: none).
        # Наличие в DOM достаточно для подтверждения корректной инициализации редактора.

    # --- Шаг 7: Проверка наличия и видимости iframe редактора ---
    with allure.step("Проверка iframe, в котором рендерится TinyMCE"):
        assert iframe_locator.count() > 0, "iframe редактора отсутствует в DOM"
        # Для iframe важно проверить, что он не скрыт, иначе редактор не будет виден пользователю
        assert iframe_locator.is_visible(), "iframe редактора не виден (возможно, скрыт стилями)"

    # --- Шаг 8: Проверка вспомогательных элементов страницы ---
    with allure.step("Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.count() > 0, "Ссылка 'Skip' отсутствует в DOM"
        assert home_link_locator.count() > 0, "Ссылка 'Home' отсутствует в DOM"
        assert footer_locator.count() > 0, "Футер страницы отсутствует в DOM"

    # --- Шаг 9: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Текстовое поле: {'НАЙДЕНО В DOM' if textarea_locator.count() > 0 else 'НЕ НАЙДЕНО'} (скрыто намеренно)\n"
            f"iframe редактора: {'НАЙДЕН И ВИДЕН' if iframe_locator.is_visible() else 'НЕ НАЙДЕН ИЛИ НЕ ВИДЕН'}\n"
            f"Вспомогательные элементы: Skip={skip_link_locator.count() > 0}, Home={home_link_locator.count() > 0}, Footer={footer_locator.count() > 0}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки WYSIWYG Editor",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 10: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir / "wysiwyg_ed_page_open.png"
        page.screenshot(path=str(screenshot_path))
        allure.attach.file(
            str(screenshot_path),
            name="Скриншот страницы WYSIWYG Editor",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 11: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница WYSIWYG Editor загружена корректно\n"
            "✓ URL соответствует ожидаемому (/tinymce)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Текстовое поле (основа редактора) присутствует в DOM (скрыто намеренно)\n"
            "✓ iframe редактора присутствует и виден\n"
            "✓ Вспомогательные элементы (Skip, Home, Footer) присутствуют\n"
            "⚠️ Примечание: Исходный textarea скрыт (display: none) — это нормальное поведение TinyMCE.\n"
            "⚠️ Проверка интерактивного поведения (работа с содержимым редактора) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы WYSIWYG Editor",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница WYSIWYG Editor успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Текстовое поле: {'ПРИСУТСТВУЕТ В DOM' if textarea_locator.count() > 0 else 'НЕ НАЙДЕНО'} (скрыто)")
    debug_print(f"🖥️ iframe редактора: {'ВИДЕН' if iframe_locator.is_visible() else 'НЕ ВИДЕН'}")
    debug_print(f"⚙️ Вспомогательные элементы: Skip={skip_link_locator.count() > 0}, Home={home_link_locator.count() > 0}, Footer={footer_locator.count() > 0}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")