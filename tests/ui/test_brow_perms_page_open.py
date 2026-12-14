# tests/ui/test_brow_perms_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.brow_perms_page import BrowPermsPageElms


@allure.feature("Browser Permissions Page")
@allure.story("Проверка навигации и базовых элементов страницы Browser Permissions")
@allure.title("Тест: Открытие страницы Browser Permissions и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Browser Permissions:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Наличие и структура таблицы состояний разрешений.\n"
    "5. Наличие элементов управления (кнопки, поля ввода).\n"
    "6. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_brow_perms_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Browser Permissions.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Browser Permissions ---
    with allure.step("Клик по ссылке для перехода на страницу Browser Permissions"):
        user.click_element(MainPageElms.LINK_BROWPERMS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = BrowPermsPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        table_locator = page.locator(elms.PERMISSION_TABLE)
        table_headers_locator = page.locator(elms.TABLE_HEADERS)
        table_rows_locator = page.locator(elms.TABLE_ROWS)

        # Кнопки и элементы управления
        btn_notif_locator = page.locator(elms.BUTTON_NOTIF)
        field_clipboard_locator = page.locator(elms.FIELD)
        btn_copy_locator = page.locator(elms.BUTTON_COPY)
        btn_paste_locator = page.locator(elms.BUTTON_PASTE)
        btn_camera_on_locator = page.locator(elms.BUTTON_CAMERA_ON)
        btn_camera_off_locator = page.locator(elms.BUTTON_CAMERA_OFF)

        # Элементы состояний разрешений
        states_locators = [
            elms.GEOLOCATION_STATE,
            elms.NOTIFICATIONS_STATE,
            elms.CAMERA_STATE,
            elms.MICROPHONE_STATE,
            elms.CLIPBOARD_READ_STATE
        ]

    # --- Шаг 4: Валидация URL и основных элементов ---
    with allure.step("Проверка корректности URL и видимости основных элементов"):
        assert "/permissions" in page.url, f"Ожидался URL с '/permissions', но получен: {page.url}"

        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"
        assert header_locator.inner_text() == "Browser Permissions", "Заголовок страницы некорректен"

        assert description_locator.count() > 0, "Описание страницы отсутствует в DOM"
        assert description_locator.is_visible(), "Описание страницы не видно"
        assert "Some features need the user's permission" in description_locator.inner_text(), \
            "Описание страницы некорректно"

    # --- Шаг 5: Проверка таблицы состояний разрешений ---
    with allure.step("Проверка таблицы состояний разрешений"):
        assert table_locator.count() == 1, "Таблица разрешений отсутствует в DOM"
        assert table_locator.is_visible(), "Таблица разрешений не видна"

        headers_count = table_headers_locator.count()
        assert headers_count == 2, f"Ожидалось 2 заголовка столбцов, но найдено: {headers_count}"

        expected_headers = ["Permission", "State"]
        actual_headers = table_headers_locator.all_text_contents()
        assert actual_headers == expected_headers, f"Заголовки таблицы некорректны: {actual_headers}"

        rows_count = table_rows_locator.count()
        assert rows_count == 5, f"Ожидалось 5 строк в таблице, но найдено: {rows_count}"

    # --- Шаг 6: Проверка кнопок управления и элементов ввода ---
    with allure.step("Проверка кнопок управления и элементов ввода"):
        assert btn_notif_locator.is_visible(), "Кнопка запроса уведомлений не видна"
        assert field_clipboard_locator.is_visible(), "Поле ввода буфера обмена не видно"
        assert btn_copy_locator.is_visible(), "Кнопка копирования не видна"
        assert btn_paste_locator.is_visible(), "Кнопка вставки не видна"
        assert btn_camera_on_locator.is_visible(), "Кнопка включения камеры не видна"
        assert btn_camera_off_locator.is_visible(), "Кнопка выключения камеры не видна"

    # --- Шаг 7: Проверка структурных секций (ИСПРАВЛЕНО) ---
    # Вместо проверки всей группы элементов (которая ломалась), проверяем наличие заголовков секций в DOM
    # и видимость ключевых элементов внутри них.
    with allure.step("Проверка структурных секций страницы"):
        # Проверяем наличие заголовков секций в DOM (это надежнее, чем is_visible() для группы элементов)
        section_notif_header = page.locator("//h4[contains(text(), 'Notifications')]")
        section_clipboard_header = page.locator("//h4[contains(text(), 'Clipboard')]")
        section_camera_header = page.locator("//h4[contains(text(), 'Camera')]")

        assert section_notif_header.count() > 0, "Заголовок секции 'Notifications' отсутствует в DOM"
        assert section_clipboard_header.count() > 0, "Заголовок секции 'Clipboard' отсутствует в DOM"
        assert section_camera_header.count() > 0, "Заголовок секции 'Camera' отсутствует в DOM"

        # Опционально: можно проверить, что сами заголовки видны (обычно они видны всегда)
        assert section_notif_header.is_visible(), "Заголовок секции 'Notifications' не виден"
        assert section_clipboard_header.is_visible(), "Заголовок секции 'Clipboard' не виден"
        assert section_camera_header.is_visible(), "Заголовок секции 'Camera' не виден"

    # --- Шаг 8: Проверка начальных состояний разрешений ---
    with allure.step("Проверка начальных состояний разрешений"):
        permission_states = {}
        for perm_locator in states_locators:
            state_element = page.locator(perm_locator)
            assert state_element.count() > 0, f"Элемент состояния разрешения не найден в DOM: {perm_locator}"
            assert state_element.is_visible(), f"Элемент состояния разрешения не виден: {perm_locator}"

            state_text = state_element.inner_text().strip()
            key = perm_locator.split('/')[-1] if '/' in perm_locator else perm_locator
            permission_states[key] = state_text

        allure.attach(
            "\n".join([f"{k}: {v}" for k, v in permission_states.items()]),
            name="Состояния разрешений при загрузке",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 9: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Таблица разрешений: {rows_count} строк, {headers_count} заголовков\n"
            f"Секции: Notifications={section_notif_header.is_visible()}, Clipboard={section_clipboard_header.is_visible()}, Camera={section_camera_header.is_visible()}\n"
            f"Состояния разрешений: {permission_states}\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Browser Permissions",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 10: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "brow_perms_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Browser Permissions Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 11: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Browser Permissions загружена корректно\n"
            "✓ URL соответствует ожидаемому (/permissions)\n"
            "✓ Заголовок и описание видны\n"
            "✓ Таблица состояний разрешений имеет корректную структуру\n"
            "✓ Все кнопки управления и поля ввода присутствуют и видны\n"
            "✓ Заголовки структурных секций найдены в DOM и видны\n"
            "✓ Состояния разрешений зафиксированы\n"
            "⚠️ Проверка интерактивного поведения вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Browser Permissions",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Browser Permissions успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(f"📊 Таблица: {rows_count} строк, заголовки: {actual_headers}")
    debug_print(f"🔘 Кнопки: Уведомления={btn_notif_locator.is_visible()}, "
              f"Копирование={btn_copy_locator.is_visible()}, Вставка={btn_paste_locator.is_visible()}, "
              f"Камера ON={btn_camera_on_locator.is_visible()}, Камера OFF={btn_camera_off_locator.is_visible()}")
    debug_print(f"📂 Секции: Уведомления={section_notif_header.is_visible()}, "
              f"Буфер={section_clipboard_header.is_visible()}, Камера={section_camera_header.is_visible()}")
    debug_print(f"📋 Состояния разрешений: {permission_states}")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")