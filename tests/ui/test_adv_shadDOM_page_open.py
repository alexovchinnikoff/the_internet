# tests/ui/test_adv_shadDOM_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_shad_DOM_page import AdvShadDOMPage, AdvShadDOMPageElms


@allure.feature("Advanced Shadow DOM Page")
@allure.story("Проверка навигации и базовых элементов страницы Advanced Shadow DOM")
@allure.title("Тест: Открытие страницы Advanced Shadow DOM и валидация контента")
@allure.description(
    "Проверяет базовый сценарий открытия страницы Advanced Shadow DOM:\n"
    "1. Переход на страницу с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описательного текста.\n"
    "4. Наличие и базовая структура кастомных элементов (cards).\n"
    "5. Проверка работы слотов (Light DOM content).\n"
    "6. Проверка элементов формы и рейтингов.\n"
    "7. Фиксацию результатов в отчёте Allure и скриншот.\n\n"
    "Примечание: проверка интерактивного поведения (клики, отправка формы, выбор звёзд) "
    "вынесена в отдельные тесты."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_shad_dom_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы Advanced Shadow DOM:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - корректность URL;
    - наличие кастомных элементов, слотов, полей формы и кнопок рейтинга.

    Проверка интерактивного поведения (работа с Shadow DOM через JS, клики)
    вынесена в отдельные тесты.
    """
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Advanced Shadow DOM ---
    with allure.step("Клик по ссылке для перехода на страницу Advanced Shadow DOM"):
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        elms = AdvShadDOMPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        # Кастомные элементы (контейнеры)
        outer_card_locator = page.locator(elms.OUTER_CARD)
        closed_card_locator = page.locator(elms.CLOSED_CARD)
        slot_card_locator = page.locator(elms.SLOT_CARD)

        # Элементы внутри слотов (Light DOM)
        slot_title_locator = page.locator(elms.SLOT_TITLE_CONTENT)
        slot_body_locator = page.locator(elms.SLOT_BODY_CONTENT)

        # Элементы формы
        field_name_locator = page.locator(elms.FIELD_NAME)
        submit_button_locator = page.locator(elms.SUBMIT_BUTTON)
        form_result_locator = page.locator(elms.FORM_RESULT)

        # Поле ввода в closed shadow root (доступен только через JS/shadowRoot)
        field_closed_locator = page.locator(elms.FIELD)

        # Элементы рейтинга
        star_1_locator = page.locator(elms.STAR_1)
        star_2_locator = page.locator(elms.STAR_2)
        star_3_locator = page.locator(elms.STAR_3)
        star_4_locator = page.locator(elms.STAR_4)
        star_5_locator = page.locator(elms.STAR_5)

        rating_elm = page.locator(elms.RATING_ELM)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        # Проверяем URL
        assert "/shadowdom_advanced" in page.url, f"Ожидался URL с '/shadowdom_advanced', но получен: {page.url}"

        # Проверяем заголовок
        assert header_locator.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем описание
        assert description_locator.count() > 0, "Описание страницы отсутствует в DOM"
        assert description_locator.is_visible(), "Описание страницы не видно"

        # Проверяем наличие кастомных элементов (cards)
        assert outer_card_locator.count() > 0, "Элемент 'outer-card' отсутствует в DOM"
        assert closed_card_locator.count() > 0, "Элемент 'closed-card' отсутствует в DOM"
        assert slot_card_locator.count() > 0, "Элемент 'slot-card' отсутствует в DOM"

    # --- Шаг 5: Проверка содержимого слотов (Light DOM) ---
    with allure.step("Проверка содержимого слотов (Light DOM)"):
        # Проверяем, что контент слотов присутствует в DOM
        assert slot_title_locator.count() > 0, "Контент заголовка в слоте не найден"
        assert slot_title_locator.is_visible(), "Контент заголовка в слоте не виден"

        assert slot_body_locator.count() > 0, "Контент тела в слоте не найден"
        assert slot_body_locator.is_visible(), "Контент тела в слоте не виден"

    # --- Шаг 6: Проверка элементов формы ---
    with allure.step("Проверка элементов формы"):
        assert field_name_locator.count() > 0, "Поле ввода 'name' отсутствует в DOM"
        assert field_name_locator.is_visible(), "Поле ввода 'name' не видно"
        assert field_name_locator.is_enabled(), "Поле ввода 'name' не активно"

        assert submit_button_locator.count() > 0, "Кнопка 'Submit' отсутствует в DOM"
        assert submit_button_locator.is_visible(), "Кнопка 'Submit' не видна"

        assert form_result_locator.count() > 0, "Элемент результата формы отсутствует в DOM"
        # Элемент результата может быть скрыт, если форма не отправлена
        # assert form_result_locator.is_visible(), "Элемент результата формы не виден"

        # --- Шаг 7: Проверка элементов рейтинга (звёзд) ---
    with allure.step("Проверка элементов рейтинга (звёзд) через Shadow DOM"):
        # Находим кастомный элемент <star-rating>
        try:
            # Получаем доступ к Shadow DOM через evaluate
            stars_data = rating_elm.evaluate("""
                (el) => {
                    const shadowRoot = el.shadowRoot;
                    if (!shadowRoot) {
                        throw new Error('Shadow DOM не найден');
                    }

                    const buttons = shadowRoot.querySelectorAll('button');
                    return Array.from(buttons).map(button => ({
                        id: button.id,
                        visible: !button.hidden && button.offsetParent !== null,
                        text: button.textContent.trim()
                    }));
                }
            """)

            debug_print(f"🔍 Найдено звёзд в Shadow DOM: {len(stars_data)}")
            assert len(stars_data) == 5, f"Ожидалось 5 звёзд, найдено: {len(stars_data)}"

            for star in stars_data:
                assert star['visible'] is True, f"Звезда {star['id']} не видна"
                debug_print(f"✅ Звезда {star['id']}: '{star['text']}' — присутствует и видна")

            debug_print("✅ Все 5 звёзд успешно найдены внутри Shadow DOM элемента star-rating")

        except Exception as e:
            debug_print(f"❌ Ошибка при работе с Shadow DOM: {e}")
            raise

    # --- Шаг 8: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {'ВИДНО' if description_locator.is_visible() else 'НЕ ВИДНО'}\n"
            f"Кастомные элементы (cards): Outer={outer_card_locator.count()}, Closed={closed_card_locator.count()}, Slot={slot_card_locator.count()}\n"
            f"Слоты (Light DOM): Заголовок={slot_title_locator.inner_text()[:50]}..., Тело={slot_body_locator.inner_text()[:50]}...\n"
            f"Форма: Поле 'name'={field_name_locator.is_visible()}, Кнопка 'Submit'={submit_button_locator.is_visible()}\n"
            f"Рейтинг: Все 5 звёзд присутствуют и видны\n"
            f"Статус: Все базовые элементы присутствуют",
            name="Детали проверки Advanced Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 9: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = screenshot_dir/"adv_shad_dom_page_open.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Advanced Shadow DOM Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 10: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Advanced Shadow DOM загружена корректно\n"
            "✓ URL соответствует ожидаемому (/shadowdom_advanced)\n"
            "✓ Заголовок и описание видны\n"
            "✓ Кастомные элементы (outer-card, closed-card, slot-card) присутствуют в DOM\n"
            "✓ Контент слотов (Light DOM) отображается корректно\n"
            "✓ Элементы формы (поле ввода, кнопка Submit) присутствуют и активны\n"
            "✓ Все 5 элементов рейтинга (звёзд) присутствуют и видны\n"
            "⚠️ Проверка интерактивного поведения (работа с Shadow DOM, клики, форма) вынесена в отдельные тесты",
            name="Итог проверки открытия страницы Advanced Shadow DOM",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница Advanced Shadow DOM успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()[:100]}...")
    debug_print(
            f"🃏 Кастомные элементы: Outer Card={outer_card_locator.count()}, Closed Card={closed_card_locator.count()}, Slot Card={slot_card_locator.count()}")
    debug_print(
            f"📎 Слоты: Заголовок='{slot_title_locator.inner_text()[:50]}...', Тело='{slot_body_locator.inner_text()[:50]}...'")
    debug_print(f"📋 Форма: Поле 'name'={field_name_locator.is_visible()}, Submit={submit_button_locator.is_visible()}")
    debug_print(f"⭐ Рейтинг: Все звёзды видны")
    debug_print(f"📸 Скриншот сохранён: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")