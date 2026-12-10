# tests/ui/test_adv_shadDOM_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.shad_dom_page import ShadDomPageElms

@allure.feature("Shadow DOM")
@allure.story("Навигация на страницу Shadow DOM и проверка работы с Web Components")
@allure.title("Тест: Работа с Shadow DOM, слотами и кастомными элементами")
@allure.description(
    "Проверяет полный сценарий работы со страницей Shadow DOM:\n"
    "1. Переход на страницу Shadow DOM.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка и шаблона.\n"
    "4. Наличие и количество кастомных элементов.\n"
    "5. Работу слотов (Light DOM).\n"
    "6. Доступ к элементам внутри Shadow DOM.\n"
    "7. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_shadow_dom_page_open(page: Page):
    """
    Проверяет работу с Shadow DOM и Web Components:
    - навигацию с главной страницы;
    - загрузку контента;
    - валидацию URL и ключевых элементов;
    - работу слотов (Light DOM);
    - доступ к элементам внутри Shadow DOM;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Shadow DOM ---
    with allure.step("Клик по ссылке для перехода на страницу Shadow DOM"):
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        user.wait_sec(5)  # Увеличенное время для загрузки страницы с Web Components

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Shadow DOM"):
        elms = ShadDomPageElms()

        header_locator = page.locator(elms.HEADER)
        template_locator = page.locator(elms.TEMPLATE)
        custom_elements_locator = page.locator(elms.CUSTOM_ELEMENT)
        first_slot_locator = page.locator(elms.FIRST_SLOT_CONTENT)
        second_slot_locator = page.locator(elms.SECOND_SLOT_CONTENT)
        first_custom_locator = page.locator(elms.FIRST_CUSTOM_ELEMENT)
        second_custom_locator = page.locator(elms.SECOND_CUSTOM_ELEMENT)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        # Убеждаемся, что перешли на нужную страницу
        assert "/shadowdom_advanced" in page.url, f"Ожидался URL с '/shadowdom_advanced', но получен: {page.url}"

        # Проверяем видимость заголовка и шаблона
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert template_locator.is_visible(), "Шаблон не найден в DOM"

    # --- Шаг 5: Проверка количества кастомных элементов ---
    with allure.step("Проверка количества кастомных элементов"):
        count = custom_elements_locator.count()
        assert count == 2, f"Ожидается 2 кастомных элемента, найдено: {count}"

    # --- Шаг 6: Проверка содержимого слотов (Light DOM) ---
    with allure.step("Проверка содержимого слотов (Light DOM)"):
        first_span_text = first_slot_locator.inner_text()
        assert first_span_text == "Let's have some different text!", f"Текст первого слота некорректен: {first_span_text}"

        second_ul_items = second_slot_locator.locator("li").all_text_contents()
        expected_items = ["Let's have some different text!", "In a list!"]
        assert second_ul_items == expected_items, f"Список второго слота некорректен: {second_ul_items}"

    # --- Шаг 7: Проверка доступа к элементам внутри Shadow DOM ---
    with allure.step("Проверка доступа к элементам внутри Shadow DOM"):
        # Получаем текст параграфа внутри Shadow DOM первого элемента
        first_shadow_text = page.evaluate(
            """(element) => {
                const shadow = element.shadowRoot;
                return shadow.querySelector('p').innerText;
            }""",
            first_custom_locator.first
        )
        assert first_shadow_text == "Let's have some different text!", f"Текст в Shadow DOM некорректен: {first_shadow_text}"

        # Получаем текст параграфа внутри Shadow DOM второго элемента
        second_shadow_text = page.evaluate(
            """(element) => {
                const shadow = element.shadowRoot;
                return shadow.querySelector('p').innerText;
            }""",
            second_custom_locator.first
        )
        # Здесь будет текст списка, так как в слот передан <ul>, а не текст
        assert "In a list!" in second_shadow_text, f"Некорректное содержимое Shadow DOM для второго элемента: {second_shadow_text}"

    # --- Шаг 8: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки Shadow DOM"):
        allure.attach(
            f"Количество кастомных элементов: {count}\n"
            f"Текст первого слота: {first_span_text}\n"
            f"Элементы второго слота: {second_ul_items}\n"
            f"Текст в Shadow DOM (первый элемент): {first_shadow_text}\n"
            f"Текст в Shadow DOM (второй элемент): {second_shadow_text}",
            name="Детали проверки Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 9: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/shad_dom_page.png"  # Относительный путь — безопаснее
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Shadow DOM",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все проверки пройдены"):
        allure.attach(
            "✓ Страница Shadow DOM загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и шаблон видны\n"
            "✓ Найдено 2 кастомных элемента\n"
            "✓ Слоты (Light DOM) работают корректно\n"
            "✓ Доступ к элементам внутри Shadow DOM подтверждён",
            name="Итог проверки Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница Shadow DOM успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    print(f"🧩 Количество кастомных элементов: {count}")
    print(f"📎 Текст первого слота: {first_span_text}")
    print(f"📎 Элементы второго слота: {second_ul_items}")
    print(f"👁️ Текст в Shadow DOM (первый элемент): {first_shadow_text}")
    print(f"👁️ Текст в Shadow DOM (второй элемент): {second_shadow_text}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")