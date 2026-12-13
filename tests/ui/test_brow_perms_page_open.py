# tests/ui/test_brow_perms_page_open.py
import os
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
    "5. Наличие элементов управления (кнопки, поля ввода) для уведомлений, буфера обмена и камеры.\n"
    "6. Наличие структурных секций страницы.\n"
    "7. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (запрос разрешений, копирование/вставка, работа камеры) "
    "вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_brow_perms_page_open(page: Page):
    """
    Проверяет открытие страницы Browser Permissions:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие таблицы разрешений, кнопок управления и секций.

    Проверка интерактивного поведения (работа с разрешениями, камерой, буфером)
    вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Browser Permissions ---
    with allure.step("Клик по ссылке для перехода на страницу Browser Permissions"):
        user.click_element(MainPageElms.LINK_BROWPERMS)
        page.wait_for_load_state("networkidle")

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

        # Секции страницы
        section_notif_locator = page.locator(elms.NOTIFICATIONS_SECTION)
        section_clipboard_locator = page.locator(elms.CLIPBOARD_SECTION)
        section_camera_locator = page.locator(elms.CAMERA_SECTION)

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

    # --- Шаг 6: Проверка кнопок управления и элементов ---
    with allure.step("Проверка кнопок управления и элементов ввода"):
        assert btn_notif_locator.is_visible(), "Кнопка запроса уведомлений не видна"
        assert field_clipboard_locator.is_visible(), "Поле ввода буфера обмена не видно"
        assert btn_copy_locator.is_visible(), "Кнопка копирования не видна"
        assert btn_paste_locator.is_visible(), "Кнопка вставки не видна"
        assert btn_camera_on_locator.is_visible(), "Кнопка включения камеры не видна"
        assert btn_camera_off_locator.is_visible(), "Кнопка выключения камеры не видна"

    # --- Шаг 7: Проверка структурных секций страницы ---
    with allure.step("Проверка структурных секций страницы"):
        assert section_notif_locator.is_visible(), "Секция уведомлений не видна"
        assert section_clipboard_locator.is_visible(), "Секция буфера обмена не видна"
        assert section_camera_locator.is_visible(), "Секция камеры не видна"

    # --- Шаг 8: Проверка начальных состояний разрешений ---
    with allure.step("Проверка начальных состояний разрешений"):
        permission_states = {}
        for perm_locator in states_locators:
            state_element = page.locator(perm_locator)
            assert state_element.count() > 0, f"Элемент состояния разрешения не найден в DOM: {perm_locator}"
            assert state_element.is_visible(), f"Элемент состояния разрешения не виден: {perm_locator}"
            # Извлекаем текст состояния
            state_text = state_element.inner_text().strip()
            # Используем часть локатора как ключ для читаемости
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
            f"Описание: {'ВИДНО' if description_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Таблица разрешений: {'НАЙДЕНА И ВИДНА' if table_locator.is_visible() else 'НЕ НАЙДЕНА ИЛИ НЕ ВИДНА'}\n"
            f"Количество строк в таблице: {rows_count}\n"
            f"Заголовки столбцов: {actual_headers}\n"
            f"Все основные элементы управления видны\n"
            f"Секции страницы: Уведомления={section_notif_locator.is_visible()}, "
            f"Буфер={section_clipboard_locator.is_visible()}, Камера={section_camera_locator.is_visible()}\n"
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
            "✓ Таблица состояний разрешений присутствует и имеет корректную структуру (5 строк, 2 столбца)\n"
            "✓ Все кнопки управления и поля ввода присутствуют и видны\n"
            "✓ Структурные секции страницы (Уведомления, Буфер, Камера) видны\n"
            "✓ Состояния разрешений зафиксированы\n"
            "⚠️ Проверка интерактивного поведения (запрос разрешений, работа камеры, буфер обмена) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Browser Permissions",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print(f"\n✅ Страница Browser Permissions успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
        print(f"📊 Таблица разрешений: {table_locator.count()} шт., строк: {rows_count}, заголовков: {headers_count}")
        print(f"📋 Заголовки столбцов: {actual_headers}")
        print(f"🔘 Кнопки и поля: Уведомления={btn_notif_locator.is_visible()}, "
              f"Поле буфера={field_clipboard_locator.is_visible()}, "
              f"Копирование={btn_copy_locator.is_visible()}, Вставка={btn_paste_locator.is_visible()}, "
              f"Камера ON={btn_camera_on_locator.is_visible()}, Камера OFF={btn_camera_off_locator.is_visible()}")
        print(f"📂 Секции: Уведомления={section_notif_locator.is_visible()}, "
              f"Буфер={section_clipboard_locator.is_visible()}, Камера={section_camera_locator.is_visible()}")
        print(f"📋 Состояния разрешений: {permission_states}")
        print(f"📸 Скриншот сохранён: {screenshot_path}")
        print("✅ Все базовые проверки пройдены")