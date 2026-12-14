# tests/ui/test_adv_shadDOM_shadow_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_shad_DOM_page import AdvShadDOMPageElms

@allure.feature("Shadow DOM")
@allure.story("Навигация на страницу Advanced Shadow DOM и проверка работы с Web Components")
@allure.title("Тест: Работа с Advanced Shadow DOM, вложенными тенями и кастомными элементами")
@allure.description(
    "Проверяет полный сценарий работы со страницей Advanced Shadow DOM:\n"
    "1. Переход на страницу.\n"
    "2. Корректность URL.\n"
    "3. Видимость заголовка и описания.\n"
    "4. Доступ к элементам внутри Shadow DOM.\n"
    "5. Работу кастомных элементов и слотов.\n"
    "6. Функциональность формы внутри Shadow DOM.\n"
    "7. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_shadow_dom_shadow_open(page: Page):
    """
    Проверяет работу с Advanced Shadow DOM:
    - навигацию с главной страницы;
    - загрузку контента;
    - валидацию URL и ключевых элементов;
    - доступ к элементам внутри вложенных Shadow DOM;
    - работу кастомных элементов, слотов и форм;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу Advanced Shadow DOM ---
    with allure.step("Клик по ссылке для перехода на страницу Advanced Shadow DOM"):
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        page.wait_for_load_state("networkidle")  # Ждём полной загрузки страницы

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы Advanced Shadow DOM"):
        elms = AdvShadDOMPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        outer_card_locator = page.locator(elms.OUTER_CARD)
        closed_card_locator = page.locator(elms.CLOSED_CARD)
        slot_card_locator = page.locator(elms.SLOT_CARD)
        card_button_locator = page.locator(elms.CARD_BUTTON)
        after_click_locator = page.locator(elms.AFTER_CLICK)
        field_locator = page.locator(elms.FIELD)
        slot_title_content = page.locator(elms.SLOT_TITLE_CONTENT)
        slot_body_content = page.locator(elms.SLOT_BODY_CONTENT)
        field_name_locator = page.locator(elms.FIELD_NAME)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        form_result_locator = page.locator(elms.FORM_RESULT)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/shadowdom_advanced" in page.url, f"Ожидался URL с '/shadowdom_advanced', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Проверка кастомных элементов ---
    with allure.step("Проверка видимости кастомных элементов"):
        assert outer_card_locator.is_visible(), "Кастомный элемент Outer Card не виден"
        assert closed_card_locator.is_visible(), "Кастомный элемент Closed Card не виден"
        assert slot_card_locator.is_visible(), "Кастомный элемент Slot Card не виден"

    # --- Шаг 6: Доступ к элементам внутри Shadow DOM ---
    with allure.step("Проверка доступа к элементам внутри Shadow DOM"):
        # Для outer-card (открытый Shadow DOM)
        outer_shadow_text = page.evaluate(
            """(element) => {
                const shadow = element.shadowRoot;
                return shadow.querySelector('p').innerText;
            }""",
            outer_card_locator.first
        )
        assert "Outer card content" in outer_shadow_text, f"Некорректное содержимое в outer-card: {outer_shadow_text}"

    # --- Шаг 7: Проверка слотов ---
    with allure.step("Проверка содержимого слотов (Light DOM)"):
        assert slot_title_content.is_visible(), "Заголовок в слоте не виден"
        assert slot_body_content.is_visible(), "Тело в слоте не видно"

        slot_title = slot_title_content.inner_text()
        slot_body = slot_body_content.inner_text()

        assert slot_title == "Title from the light DOM", f"Заголовок в слоте некорректен: {slot_title}"
        assert slot_body == "Body from the light DOM", f"Тело в слоте некорректно: {slot_body}"

    # --- Шаг 8: Взаимодействие с формой внутри Shadow DOM ---
    with allure.step("Заполнение формы и отправка"):
        field_name_locator.fill("Test User")
        submit_button_locator.click()

        # Ждём результата отправки формы
        form_result_locator.wait_for(state="visible", timeout=3000)
        form_result_text = form_result_locator.inner_text()
        assert "Form submitted successfully" in form_result_text, f"Форма не отправлена корректно: {form_result_text}"

    # --- Шаг 9: Проверка звёздного рейтинга ---
    with allure.step("Проверка звёздного рейтинга"):
        star_buttons = [
            elms.STAR_1, elms.STAR_2, elms.STAR_3, elms.STAR_4, elms.STAR_5
        ]

        for star_locator in star_buttons:
            star_element = page.locator(star_locator)
            assert star_element.is_visible(), f"Кнопка звезды не видна: {star_locator}"

    # --- Шаг 10: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки Advanced Shadow DOM"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Outer-card содержимое: {outer_shadow_text}\n"
            f"Слотовый заголовок: {slot_title}\n"
            f"Слотовое тело: {slot_body}\n"
            f"Результат формы: {form_result_text}",
            name="Детали проверки Advanced Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 11: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/adv_shad_dom_page_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Advanced Shadow DOM",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все проверки пройдены"):
        allure.attach(
            "✓ Страница Advanced Shadow DOM загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание видны\n"
            "✓ Кастомные элементы (Outer, Closed, Slot) найдены\n"
            "✓ Доступ к элементам внутри Shadow DOM подтверждён\n"
            "✓ Слоты (Light DOM) работают корректно\n"
            "✓ Форма внутри Shadow DOM работает\n"
            "✓ Звёздный рейтинг доступен\n",
            name="Итог проверки Advanced Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Advanced Shadow DOM успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    print(f"🧩 Содержимое outer-card: {outer_shadow_text}")
    print(f"📎 Заголовок в слоте: {slot_title}")
    print(f"📎 Тело в слоте: {slot_body}")
    print(f"📝 Результат формы: {form_result_text}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")