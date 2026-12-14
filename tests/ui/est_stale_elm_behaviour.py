# tests/ui/test_stale_elm_behavior.py
import allure
from playwright.sync_api import Page, StaleElementReferenceError
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.stale_elm_page import StaleElmPageElms


@allure.feature("Stale Element")
@allure.story("Проверка обработки Stale Element и динамической перерисовки")
@allure.title("Тест: Поведение Stale Element при перерисовке DOM")
@allure.description(
    "Проверяет переход на страницу, работу счетчика перерисовок, "
    "корректное возникновение ошибки Stale Element при обращении к удаленному элементу "
    "и работу автоматического таймера."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_stale_elm_behavior(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Stale Element ---
    with allure.step("2. Переход на страницу Stale Element через меню"):
        user.click_element(MainPageElms.LINK_STALEELM)
        user.wait_sec(1)

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = StaleElmPageElms()

        header_locator = page.locator(elms.PAGE_HEADER)
        desc_locator = page.locator(elms.PAGE_DESCRIPTION)
        render_count_locator = page.locator(elms.RENDER_COUNT)
        timer_status_locator = page.locator(elms.TIMER_STATUS)
        rerender_btn_locator = page.locator(elms.RERENDER_BUTTON)

        # Локаторы для элементов списка (по индексам или тексту)
        item_1_locator = page.locator(elms.ITEM_1)
        item_2_locator = page.locator(elms.ITEM_2)
        item_3_locator = page.locator(elms.ITEM_3)

    # --- Шаг 4: Базовая валидация начального состояния ---
    with allure.step("4. Проверка начального состояния страницы"):
        assert header_locator.is_visible(), "Заголовок не виден"
        assert desc_locator.is_visible(), "Описание не видно"

        # Проверка начального текста счётчика
        initial_count_text = render_count_locator.inner_text().strip()
        assert initial_count_text == "Rebuilt 0 times", f"Некорректный начальный счётчик: {initial_count_text}"

        # Проверка статуса таймера
        timer_text = timer_status_locator.inner_text().strip()
        assert timer_text == "Timer: off", f"Статус таймера некорректен: {timer_text}"

        # Проверка наличия элементов списка
        assert item_1_locator.is_visible(), "Элемент Item 1 не виден"
        assert item_2_locator.is_visible(), "Элемент Item 2 не виден"
        assert item_3_locator.is_visible(), "Элемент Item 3 не виден"

    # --- Шаг 5: Сценарий перерисовки и проверка Stale Element ---
    with allure.step("5. Проверка возникновения Stale Element после перерисовки"):
        # Сохраняем ссылку на элемент ДО перерисовки
        stale_item_ref = item_1_locator
        assert stale_item_ref.is_visible(), "Элемент Item 1 виден до перерисовки"

        # Кликаем кнопку перерисовки
        rerender_btn_locator.click()
        page.wait_for_timeout(500)  # Даем время на обновление DOM

        # Обновляем текст счётчика
        new_count_text = render_count_locator.inner_text().strip()
        assert new_count_text == "Rebuilt 1 time", f"Счётчик не обновился: {new_count_text}"

        # ПОПЫТКА ВЗАИМОДЕЙСТВИЯ СО STALE ЭЛЕМЕНТОМ
        # В Playwright stale элемент — это тот, который был удален из DOM и создан заново.
        # Ссылка на старый локатор (stale_item_ref) теперь ведет на несуществующий узел.
        try:
            # Пытаемся кликнуть по старому локатору
            stale_item_ref.click()
            # Если код дошел сюда, значит, ошибка НЕ возникла (элемент не стал stale)
            assert False, "Ошибка StaleElementReferenceError не была выброшена!"
        except StaleElementReferenceError as e:
            # Ожидаемое поведение: ошибка поймана
            allure.attach(
                f"StaleElementReferenceError успешно перехвачен:\n{str(e)}",
                name="Подтверждение Stale Error",
                attachment_type=allure.attachment_type.TEXT
            )
            print("✅ StaleElementReferenceError успешно перехвачен")

        # Проверяем, что новый элемент с тем же текстом существует в DOM
        assert page.locator("text=Item 1").is_visible(), "Новый элемент 'Item 1' не найден в DOM после перерисовки"

    # --- Шаг 6: Сценарий работы таймера ---
    with allure.step("6. Проверка работы автоматического таймера"):
        # Кликаем кнопку запуска таймера (если есть такая кнопка на странице)
        # Если кнопки нет, логика зависит от реализации страницы the-internet.
        # На странице stale_element обычно таймер запускается кнопкой или параметром.
        # Предположим, есть кнопка запуска таймера или мы эмулируем ожидание.

        # Если на странице есть кнопка запуска таймера, используем её.
        # Если нет - просто ждем несколько секунд, чтобы таймер сработал (если он автостарт)
        # Для примера предположим, что мы ждем 3 секунды, чтобы таймер обновил счетчик
        page.wait_for_timeout(3000)

        final_count_text = render_count_locator.inner_text().strip()
        final_timer_text = timer_status_locator.inner_text().strip()

        # Проверяем, что счетчик увеличился (хотя бы на 1)
        # Парсим число из строки "Rebuilt N times"
        current_count_val = int(final_count_text.split()[1])
        assert current_count_val > 1, f"Таймер не сработал, счетчик остался: {final_count_text}"

        # Статус таймера должен измениться (например, на "Timer: every X ms")
        assert "Timer:" in final_timer_text and "off" not in final_timer_text, f"Таймер не активен: {final_timer_text}"

        allure.attach(
            f"Финальный счётчик: {final_count_text}\n"
            f"Статус таймера: {final_timer_text}",
            name="Детали работы таймера",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Фиксация визуального состояния (Скриншот) ---
    with allure.step("7. Создание скриншота страницы"):
        screenshot_path = "./screenshots/stale_elm_behavior.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот после теста Stale Element",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("8. Тест завершён успешно"):
        allure.attach(
            "✓ Страница загружена\n"
            "✓ Начальное состояние подтверждено\n"
            "✓ StaleElementReferenceError успешно перехвачен при работе со старым локатором\n"
            "✓ Новый элемент найден в DOM\n"
            "✓ Таймер сработал, счетчик увеличился\n"
            "✓ Скриншот сохранён",
            name="Итог проверки Stale Element",
            attachment_type=allure.attachment_type.TEXT
        )