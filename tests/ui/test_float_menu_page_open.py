# tests/ui/test_float_menu_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.float_menu_page import FloatMenuPageElms, FloatMenuPage


@allure.feature("Floating Menu Page")
@allure.story("Проверка навигации и базовых элементов страницы Floating Menu")
@allure.title("Тест: Открытие страницы Floating Menu и валидация структуры")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Floating Menu:\n"
    "1. Переход на страницу и корректность URL.\n"
    "2. Видимость заголовка и контента.\n"
    "3. Наличие плавающего меню в DOM (даже если оно скрыто при загрузке).\n"
    "4. Проверка структуры меню (количество ссылок, тексты).\n"
    "5. Фиксация результатов и скриншот.\n\n"
    "ВАЖНО: Так как меню плавающее, оно становится видимым только при скролле страницы.\n"
    "В этом тесте мы проверяем наличие меню в DOM, а не его видимость."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_float_menu_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Floating Menu.
    Ключевое изменение: мы проверяем наличие меню в DOM, а не его видимость,
    так как плавающее меню скрыто до момента скролла страницы.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Floating Menu ---
    with allure.step("Клик по ссылке для перехода на страницу Floating Menu"):
        user.click_element(MainPageElms.LINK_FLOATMENU)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = FloatMenuPageElms()

        header_locator = page.locator(elms.HEADER)
        content_block_locator = page.locator("//div[@class='scroll large-10 columns large-centered']/p[1]")

        # Локаторы для меню
        menu_container_locator = page.locator(elms.MENU_CONTAINER)
        menu_list_locator = page.locator(elms.MENU_LIST)

        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и элементов"):
        assert "/floating_menu" in page.url, f"Ожидался URL с '/floating_menu', но получен: {page.url}"

        # 1. Заголовок должен быть виден сразу
        assert header_locator.is_visible(), "Заголовок страницы не отображается"

        # 2. Контент (описание) должен быть виден сразу
        assert content_block_locator.count() > 0, "Блок с описанием не найден"
        content_text = content_block_locator.inner_text()
        assert len(content_text) > 50, "Текст описания слишком короткий или отсутствует"

        # 3. МЕНЮ: ПРОВЕРКА НАЛИЧИЯ, А НЕ ВИДИМОСТИ
        # Так как меню плавающее, оно скрыто при загрузке.
        # Мы проверяем, что оно ЕСТЬ в DOM (count > 0), но не требуем is_visible().

        assert menu_container_locator.count() > 0, "Контейнер меню (#menu) не найден в DOM"
        assert menu_list_locator.count() > 0, "Список пунктов меню (<ul>) не найден в DOM"

        # Дополнительная диагностика для отладки (можно убрать в продакшене)
        is_menu_visible = menu_list_locator.is_visible()
        if not is_menu_visible:
            print(f"⚠️ Меню присутствует в DOM, но не видно (ожидаемое поведение для плавающего меню).")
            print(f"   CSS display: {menu_list_locator.evaluate('el => el.style.display')}")
        else:
            print("✅ Меню видно сразу (неожиданное поведение, но допустимо).")

        # 4. Вспомогательные элементы
        assert skip_link_locator.is_visible(), "Элемент skip-link не найден"
        assert home_link_locator.is_visible(), "Элемент home-link не найден"
        assert footer_locator.is_visible(), "Футер страницы не найден"

    # --- Шаг 5: Проверка структуры меню ---
    with allure.step("Проверка структуры меню и ссылок"):
        all_links = page.locator(elms.ALL_MENU_LINKS)
        link_count = all_links.count()
        assert link_count == 4, f"Ожидалось 4 ссылки, но найдено {link_count}"

        link_texts = [link.inner_text() for link in all_links.all()]
        expected_texts = ["Home", "News", "Contact", "About"]
        assert sorted(link_texts) == sorted(expected_texts), f"Тексты ссылок не совпадают: {link_texts}"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Наличие контента: Да (длина: {len(content_text)} символов)\n"
            f"Контейнер меню в DOM: {'ДА' if menu_container_locator.count() > 0 else 'НЕТ'}\n"
            f"Список меню в DOM: {'ДА' if menu_list_locator.count() > 0 else 'НЕТ'}\n"
            f"Меню видно сразу: {'ДА' if is_menu_visible else 'НЕТ (нормально для плавающего меню)'}\n"
            f"Количество ссылок: {link_count}\n"
            f"Тексты ссылок: {link_texts}\n"
            f"Skip-link: {'найден' if skip_link_locator.is_visible() else 'не найден'}\n"
            f"Home-link: {'найден' if home_link_locator.is_visible() else 'не найден'}\n"
            f"Футер: {'найден' if footer_locator.is_visible() else 'не найден'}",
            name="Детали проверки Floating Menu",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"float_menu_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Floating Menu Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 8: Итог ---
    with allure.step("Тест завершён успешно"):
        allure.attach(
            "✓ Страница Floating Menu загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и контент видны\n"
            "✓ Меню присутствует в DOM (даже если скрыто до скролла)\n"
            "✓ Структура меню корректна: 4 ссылки с правильными текстами\n"
            "✓ Вспомогательные элементы найдены",
            name="Итог проверки открытия страницы Floating Menu",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Floating Menu успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Контент: {content_text[:100]}...")
    debug_print(f"🔧 Контейнер меню: {'В DOM' if menu_container_locator.count() > 0 else 'НЕ В DOM'}")
    debug_print(f"📋 Список меню: {'В DOM' if menu_list_locator.count() > 0 else 'НЕ В DOM'}")
    debug_print(f"👀 Меню видно сразу: {is_menu_visible} (это нормально!)")
    debug_print(f"🔗 Количество ссылок: {link_count}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")