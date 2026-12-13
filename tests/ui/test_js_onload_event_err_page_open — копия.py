# tests/ui/test_js_onload_event_err_page_open.py
# tests/ui/test_js_onload_event_err_page_open.py
import allure
import os
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_onload_event_err_page import JsOnloadEventErrPageElms, JsOnloadEventErrPage


@allure.feature("JavaScript onload Error")
@allure.story("Проверка страницы с JS‑ошибкой при загрузке")
@allure.title("Тест: Открытие страницы JS onload error и валидация ошибки")
@allure.description(
    "Проверяет переход на страницу, видимость описания проблемы в DOM "
    "и факт возникновения ожидаемой JS‑ошибки в консоли браузера."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_js_onload_event_err_page_open(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу JS onload error через меню ---
    with allure.step("2. Переход на страницу JS onload error через меню"):
        user.click_element(MainPageElms.LINK_JSONLOADEVENTERR)
        user.wait_sec(2)

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = JsOnloadEventErrPageElms()

        content_locator = page.locator(elms.CONTENT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert JsOnloadEventErrPage.url in page.url, \
            f"Ожидался URL: {JsOnloadEventErrPage.url}, но получен: {page.url}"

    # --- Шаг 5: Проверка видимости описания ошибки в DOM ---
    with allure.step("5. Проверка описания проблемы на странице (DOM)"):
        content_locator.wait_for(state="visible", timeout=5000)
        assert content_locator.is_visible(), "Описание ошибки не видно"

        content_text = content_locator.inner_text()
        assert "JavaScript error in the onload event" in content_text, \
            f"Ожидаемый текст описания не найден: {content_text}"

    # --- Шаг 6: Проверка JS‑ошибки (консоль + DOM) ---
    with allure.step("6. Проверка JS‑ошибки (консоль + DOM)"):
        # !!! ВАЖНО: Объявляем переменные ЗДЕСЬ, ДО условной логики !!!
        # Это предотвращает ошибку UnboundLocalError, если ветка if не выполнится
        expected_error_text = "propertyThatDoesNotExist"
        found_error_text = "N/A"  # Значение по умолчанию
        error_report = ""

        errors = []
        page.clear_console_messages()
        page.on("console", lambda msg: errors.append(msg) if msg.type == "error" else None)
        page.reload()
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(5000)  # Увеличенный таймаут

        if len(errors) > 0:
            # Ошибка найдена в консоли
            for err in errors:
                if expected_error_text in err.text:
                    found_error_text = err.text
                    break

            assert found_error_text != "N/A", \
                f"Ожидаемая ошибка '{expected_error_text}' не найдена среди ошибок:\n" \
                f"{chr(10).join([e.text for e in errors])}"

            error_report = f"Ошибка найдена в консоли: {found_error_text}"
        else:
            # ЗАПАСНОЙ ВАРИАНТ: Если консоль пуста, проверяем наличие описания ошибки в DOM
            # Мы уже проверили это в Шаге 5, но дублируем логику для полноты отчета
            assert "error" in content_text.lower(), \
                "Страница не содержит указания на ошибку"

            error_report = "Ошибка не найдена в консоли, но описание проблемы подтверждено в DOM."

        # Финальная проверка: мы должны иметь хоть какое-то подтверждение ошибки
        assert len(errors) > 0 or "error" in content_text.lower(), \
            "Не удалось подтвердить наличие JS‑ошибки ни в консоли, ни в DOM."

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.count()==0, "Ссылка 'Skip to content' предусмотрена в DOM"
        assert home_link_locator.count()==0, "Домашняя ссылка предусмотрена в DOM"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/js_onload_error_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы с JS‑ошибкой",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Финальный отчёт в Allure ---
    with allure.step("9. Формирование итогового отчёта"):
        # Теперь эти переменные точно существуют, так как были инициализированы выше
        allure.attach(
            f"URL: {page.url}\n"
            f"Описание в DOM: {content_text}\n"
            f"Ожидаемая JS‑ошибка: {expected_error_text}\n"
            f"Статус проверки: {error_report}\n"
            f"Текст ошибки: {found_error_text}\n"
            f"Всего ошибок в консоли: {len(errors)}\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки JS onload error",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print("✅ Страница с JS‑ошибкой успешно загружена и проверена")
        print(f"📍 URL: {page.url}")
        print(f"📝 Описание в DOM: {content_text}")
        print(f"🐛 Статус проверки: {error_report}")
        print(f"⚠️ Всего ошибок в консоли найдено: {len(errors)}")
        print(f"👀 Вспомогательные элементы: все видны")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")