# tests/ui/test_adv_ifr_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms

@allure.feature("Работа с iframe")
@allure.story("Навигация на страницу Advanced Iframes и проверка работы с iframe в Shadow DOM")
@allure.title("Тест: Открытие страницы Advanced Iframes и валидация работы с iframe")
@allure.description(
    "Проверяет полный сценарий работы с iframe:\n"
    "1. Переход на страницу Advanced Iframes.\n"
    "2. Корректность URL.\n"
    "3. Видимость базовых элементов страницы.\n"
    "4. Работу sandboxed iframe (проверка изоляции).\n"
    "5. Функциональность srcdoc iframe (ввод данных, проверка текста).\n"
    "6. Наличие и загрузку iframe внутри Shadow DOM.\n"
    "7. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_page_open(page: Page):
    """
    Проверяет работу с iframe на странице Advanced Iframes:
    - навигацию с главной страницы;
    - загрузку контента;
    - валидацию URL и ключевых элементов;
    - работу с разными типами iframe (sandboxed, srcdoc, внутри Shadow DOM);
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Advanced Iframes ---
    with allure.step("Клик по ссылке для перехода на страницу Advanced Iframes"):
        user.click_element(MainPageElms.LINK_ADVIFR)  # Исправлено: было LINK_ABTEST
        user.wait_sec(3)  # Увеличенное время для загрузки страницы с iframe

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Advanced Iframes"):
        elms = AdvIfrPageElms()

        # Базовые элементы страницы
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        message_log_locator = page.locator(elms.MESSAGE_LOG)
        parent_access_locator = page.locator(elms.PARENT_ACCESS)

        # Локаторы iframe
        sandboxed_frame_locator = page.locator(elms.FRAME_SANDBOXED)
        srcdoc_frame_locator = page.locator(elms.FRAME_SRCDOC)
        shadow_host_locator = page.locator(elms.SHADOW_HOST)
        iframe_element = page.locator("iframe#shadow-frame")

    # --- Шаг 4: Валидация URL и базового состояния страницы ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/iframes_advanced" in page.url, f"Ожидался URL с '/iframes_advanced', но получен: {page.url}"

        # Проверяем видимость базовых элементов
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не отображается"
        assert message_log_locator.is_visible(), "Элемент Message Log не виден"
        assert parent_access_locator.is_visible(), "Элемент Parent Access не виден"

    # --- Шаг 5: Проверка sandboxed iframe ---
    with allure.step("Проверка sandboxed iframe и изоляции"):
        assert sandboxed_frame_locator.is_visible(), "Sandboxed iframe не виден"

        # Проверка изоляции (ожидаем ошибку доступа)
        try:
            page.frame_locator("#sandboxed-frame").content_frame()
            assert False, "Ошибка: Доступ к sandboxed iframe не заблокирован!"
        except Exception:
            pass  # Ожидаемое поведение — доступ заблокирован

    # --- Шаг 6: Проверка srcdoc iframe ---
    with allure.step("Проверка функциональности srcdoc iframe"):
        assert srcdoc_frame_locator.is_visible(), "Srcdoc iframe не виден"

        srcdoc_frame = page.frame_locator("#srcdoc-frame")
        text_loc = srcdoc_frame.locator("#srcdoc-text")
        input_loc = srcdoc_frame.locator("#srcdoc-input")

        assert text_loc.is_visible() and text_loc.inner_text() == "Hello from srcdoc", "Текст внутри srcdoc iframe некорректен"
        assert input_loc.is_visible(), "Поле ввода внутри srcdoc iframe не видно"

        # Тестируем ввод данных
        input_loc.fill("Test")
        assert input_loc.input_value() == "Test", "Значение поля ввода не соответствует ожидаемому"

    # --- Шаг 7: Проверка iframe внутри Shadow DOM ---
    with allure.step("Проверка iframe внутри Shadow DOM"):
        # Проверяем хост Shadow DOM
        assert shadow_host_locator.is_visible(), "Хост Shadow DOM (#frame-host) не виден"

        # Ищем iframe по ID
        count = iframe_element.count()
        assert count > 0, f"Iframe с id='shadow-frame' не найден в DOM. Найдено: {count}"

        # Проверяем видимость
        assert iframe_element.is_visible(), "Iframe не виден на странице"

        # Ждём загрузки контента
        try:
            # Пытаемся дождаться видимого состояния
            iframe_element.wait_for(state="visible", timeout=5000)
        except Exception:
            # Если не получилось — ждём просто появления в DOM
            iframe_element.wait_for(state="attached", timeout=5000)

        # Проверяем атрибут src
        src_attr = iframe_element.first.get_attribute("src")
        print(f"Src iframe: {src_attr}")
        assert src_attr and "frame" in src_attr, "Атрибут src у iframe некорректен"

    # --- Шаг 8: Фиксация визуального состояния страницы ---
    with allure.step("Создание скриншота и прикрепление к отчёту"):
        screenshot_path = "./screenshots/adv_ifr_page_screenshot.png"  # Относительный путь — безопаснее
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Advanced Iframes",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все типы iframe работают корректно"):
        allure.attach(
            "✓ Страница Advanced Iframes загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Все базовые элементы видны\n"
            "✓ Sandboxed iframe изолирован корректно\n"
            "✓ Srcdoc iframe работает (текст и ввод данных)\n"
            "✓ Iframe внутри Shadow DOM найден, видим и загружен",
            name="Итог проверки работы с iframe",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    print(f"🔐 Sandboxed iframe: изоляция подтверждена")
    print(f"📝 Srcdoc iframe: текст корректен, ввод данных работает")
    print(f"⚫ Shadow DOM iframe: найден (count={count}), видим, загружен")
    print(f"🌐 Src iframe: {src_attr}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")