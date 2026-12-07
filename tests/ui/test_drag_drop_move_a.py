# tests/ui/test_drag_drop_move_a.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.drag_drop_page import DragNDropPageElms


@allure.feature("Функционал Drag and Drop")
@allure.story("Проверка перетаскивания элемента A в B")
@allure.title("Тест: Перетаскивание объекта A в объект B и проверка обмена содержимым")
@allure.description(
    "Тест проверяет: "
    "1) переход на страницу Drag and Drop; "
    "2) валидацию начального состояния объектов (A и B содержат разные буквы); "
    "3) выполнение операции drag_to (перетаскивание A в B); "
    "4) проверку, что содержимое объектов корректно поменялось местами."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_drag_drop_move_a(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Открытие главной страницы и переход на Drag and Drop"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")

        user.click_element(MainPageElms.LINK_DRAGNDROP)
        page.wait_for_load_state("networkidle")
        page.wait_for_selector(DragNDropPageElms.PAGE_HEADER)

    with allure.step("2. Локализация элементов и проверка начального состояния"):
        elms = DragNDropPageElms()
        page_header = page.locator(elms.PAGE_HEADER)
        obj_a = page.locator(elms.OBJECT_LEFT)
        obj_b = page.locator(elms.OBJECT_RIGHT)
        objs = page.locator(elms.OBJECTS)

        # Получаем текст ДО перетаскивания
        text_before_a = obj_a.inner_text().strip()
        text_before_b = obj_b.inner_text().strip()

        # Валидация начального состояния
        assert text_before_a in ["A", "B"], f"В квадрате A нет ожидаемой буквы (A или B). Найдено: '{text_before_a}'"
        assert text_before_b in ["A", "B"], f"В квадрате B нет ожидаемой буквы (A или B). Найдено: '{text_before_b}'"
        assert text_before_a != text_before_b, "Надписи в квадратах одинаковые до начала теста! Ожидались разные значения."

        # Добавляем данные о начальном состоянии в отчет Allure
        allure.attach(
            f"Начальное состояние:\nКвадрат A: '{text_before_a}'\nКвадрат B: '{text_before_b}'",
            name="Начальное состояние объектов",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("3. Выполнение операции Drag and Drop (A -> B)"):
        # Перетаскиваем объект A на объект B
        obj_a.drag_to(obj_b)
        # Не используем wait_sec, так как drag_to обычно синхронная операция.
        # Если нужна пауза для анимации, лучше использовать wait_for_function, но здесь это избыточно.

    with allure.step("4. Проверка результатов перетаскивания"):
        # Получаем текст ПОСЛЕ перетаскивания
        text_after_a = obj_a.inner_text().strip()
        text_after_b = obj_b.inner_text().strip()

        # Проверяем, что содержимое поменялось местами
        assert text_after_a == text_before_b, f"Надпись в A не обновилась. Ожидалось '{text_before_b}', но получили '{text_after_a}'"
        assert text_after_b == text_before_a, f"Надпись в B не обновилась. Ожидалось '{text_before_a}', но получили '{text_after_b}'"

        # Добавляем данные о финальном состоянии в отчет
        allure.attach(
            f"Финальное состояние:\nКвадрат A: '{text_after_a}'\nКвадрат B: '{text_after_b}'",
            name="Финальное состояние объектов",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("5. Валидация URL и структуры страницы"):
        assert "/drag_and_drop" in page.url, "URL не содержит ожидаемый путь '/drag_and_drop'"
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert objs.count() == 2, "Количество объектов на странице не соответствует ожидаемому (должно быть 2)"

    with allure.step("6. Фиксация результата (скриншот)"):
        # Используем относительный путь для переносимости теста
        screenshot_path = "./screenshots/drag_drop_move_a_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="drag_drop_move_a_screenshot",
            attachment_type=allure.attachment_type.PNG
        )