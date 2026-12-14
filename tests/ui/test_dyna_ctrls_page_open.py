# tests/ui/test_dyna_cont_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_ctrls_page import DynaCtrlsPageElms, DynaCtrlsPage


@allure.feature("Dynamic Controls Page")
@allure.story("Проверка навигации и базовых элементов")
@allure.title("Тест: Открытие страницы Dynamic Controls")
@allure.description(
    "Проверяет открытие страницы Dynamic Controls:\n"
    "1. Переход с главной страницы.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка, описания и секций.\n"
    "4. Начальное состояние элементов (чекбокс, инпут).\n"
    "5. Скриншот и отчет Allure.\n\n"
    "Примечание: проверка кликов и динамического поведения вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_dyna_ctrls_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Dynamic Controls.
    Локатор описания изменен на структурный (following-sibling), чтобы избежать ошибок
    из-за несоответствия текста.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Dynamic Controls ---
    with allure.step("Переход на страницу Dynamic Controls"):
        user.click_element(MainPageElms.LINK_DYNACTRLS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("Локализация элементов"):
        elms = DynaCtrlsPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        section_remove_add_locator = page.locator(elms.SECTION_REMOVE_ADD)
        section_enable_disable_locator = page.locator(elms.SECTION_ENABLE_DISABLE)

        checkbox_locator = page.locator(elms.CHECKBOX_ELEMENT)
        btn_checkbox_locator = page.locator(elms.BTN_CHECKBOX_ACTION)

        input_locator = page.locator(elms.INPUT_FIELD)
        btn_input_locator = page.locator(elms.BTN_INPUT_ACTION)

        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка URL и базовых элементов"):
        assert "/dynamic_controls" in page.url, f"Ожидался URL с '/dynamic_controls', но получен: {page.url}"

        # Заголовок
        assert header_locator.is_visible(), "Заголовок не виден"

        # Описание (структурный локатор — надёжно)
        desc_count = description_locator.count()
        assert desc_count > 0, "Описание не найдено в DOM"
        desc_text = description_locator.inner_text()
        print(f"📄 Текст описания: '{desc_text}'")

        # Секции
        assert section_remove_add_locator.is_visible(), "Секция Remove/Add не видна"
        assert section_enable_disable_locator.is_visible(), "Секция Enable/Disable не видна"

        # Элементы управления
        assert checkbox_locator.is_visible(), "Чекбокс не виден"
        assert input_locator.is_visible(), "Поле ввода не видно"
        assert not input_locator.is_enabled(), "Поле ввода должно быть disabled"

        # Вспомогательные элементы — проверяем только наличие в DOM
        assert skip_link_locator.count() > 0, "Skip-link не найден в DOM"
        assert home_link_locator.count() > 0, "Home-link не найден в DOM"
        assert footer_locator.count() > 0, "Футер не найден в DOM"

        # Диагностика для отладки
        print(f"🔗 Skip-link: {'НАЙДЕН' if skip_link_locator.count() > 0 else 'НЕ НАЙДЕН'}")
        print(f"🏠 Home-link: {'НАЙДЕН' if home_link_locator.count() > 0 else 'НЕ НАЙДЕН'}")
        print(f"⛰️ Футер: {'НАЙДЕН' if footer_locator.count() > 0 else 'НЕ НАЙДЕН'}")

    # --- Шаг 5: Проверка текстов кнопок ---
    with allure.step("Проверка текстов кнопок"):
        btn_cb_text = btn_checkbox_locator.inner_text()
        btn_in_text = btn_input_locator.inner_text()

        assert btn_cb_text == "Remove", f"Кнопка чекбокса должна быть 'Remove', но найдена: '{btn_cb_text}'"
        assert btn_in_text == "Enable", f"Кнопка инпута должна быть 'Enable', но найдена: '{btn_in_text}'"

    # --- Шаг 6: Фиксация результатов в Allure ---
    with allure.step("Фиксация результатов"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_text}\n"
            f"Чекбокс: {'ВИДЕН' if checkbox_locator.is_visible() else 'НЕТ'}\n"
            f"Инпут: {'ВИДЕН' if input_locator.is_visible() else 'НЕТ'}, {'АКТИВЕН' if input_locator.is_enabled() else 'НЕ АКТИВЕН'}\n"
            f"Кнопка чекбокса: '{btn_cb_text}'\n"
            f"Кнопка инпута: '{btn_in_text}'\n"
            f"Skip-link: {'НАЙДЕН' if skip_link_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"Home-link: {'НАЙДЕН' if home_link_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"Футер: {'НАЙДЕН' if footer_locator.count() > 0 else 'НЕ НАЙДЕН'}\n"
            f"Статус: Все базовые проверки пройдены",
            name="Детали проверки Dynamic Controls",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Скриншот ---
    with allure.step("Создание скриншота"):
        screenshot_path = "./screenshots/dyna_ctrls_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Dynamic Controls Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Итог ---
    with allure.step("Тест завершен успешно"):
        allure.attach(
            "✓ Страница загружена корректно\n"
            "✓ URL соответствует ожидаемому (/dynamic_controls)\n"
            "✓ Заголовок и описание найдены\n"
            "✓ Обе секции (Remove/Add и Enable/Disable) присутствуют\n"
            "✓ Элементы управления (чекбокс, поле ввода) в ожидаемом состоянии\n"
            "✓ Вспомогательные элементы (skip-link, home-link, footer) найдены в DOM\n"
            "⚠️ Проверка взаимодействия с кнопками (клики, загрузка) вынесена в отдельные тесты",
            name="Итог теста",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Тест пройден!")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_text[:100]}...")
    debug_print(f"🔳 Чекбокс: {'ВИДЕН' if checkbox_locator.is_visible() else 'НЕТ'}")
    debug_print(f"🖥️ Инпут: {'ВИДЕН' if input_locator.is_visible() else 'НЕТ'}, {'АКТИВЕН' if input_locator.is_enabled() else 'НЕ АКТИВЕН'}")
    debug_print(f"🔗 Skip-link: {'НАЙДЕН' if skip_link_locator.count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"🏠 Home-link: {'НАЙДЕН' if home_link_locator.count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"⛰️ Футер: {'НАЙДЕН' if footer_locator.count() > 0 else 'НЕ НАЙДЕН'}")
    debug_print(f"📸 Скриншот сохранен: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")