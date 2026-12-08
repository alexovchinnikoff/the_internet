# tests/ui/test_nested_frames_page_open.py
import allure
from playwright.sync_api import Page
from pages.nested_frames_page import NestedFramesPageElms

@allure.feature("Nested Frames")
@allure.story("Работа с фреймами (<frameset>)")
@allure.title("Тест: Переключение между фреймами и доступ к их содержимому")
def test_nested_frames(page: Page):
    elms = NestedFramesPageElms()

    # 1. Переход на страницу с фреймами
    page.goto("https://the-internet.herokuapp.com/frames")
    page.wait_for_load_state("networkidle")

    # 2. Проверка наличия frameset
    assert page.locator(elms.FRAMESET).is_visible(), "Frameset не отображается"

    # 3. Работа с верхним фреймом (frame-top)
    page.frame("frame-top").wait_for_load_state("networkidle")  # Ждём загрузки верхнего фрейма

    # Проверяем элементы внутри верхнего фрейма
    assert page.frame("frame-top").locator(elms.TOP_FRAME_CONTENT).is_visible(), \
        "Содержимое верхнего фрейма не видно"
    assert page.frame("frame-top").locator(elms.TOP_FRAME_PARAGRAPH).is_visible(), \
        "Параграф в верхнем фрейме не виден"

    # Кликаем по ссылке внутри верхнего фрейма
    page.frame("frame-top").click(elms.TOP_FRAME_LINK)
    page.frame("frame-top").wait_for_load_state("networkidle")  # Ждём перезагрузки фрейма после клика

    # 4. Работа с нижним фреймом (frame-bottom)
    page.frame("frame-bottom").wait_for_load_state("networkidle")  # Ждём загрузки нижнего фрейма

    # Проверяем элементы внутри нижнего фрейма
    assert page.frame("frame-bottom").locator(elms.BOTTOM_FRAME_CONTENT).is_visible(), \
        "Содержимое нижнего фрейма не видно"
    assert page.frame("frame-bottom").locator(elms.BOTTOM_FRAME_PARAGRAPH).is_visible(), \
        "Параграф в нижнем фрейме не виден"

    # Кликаем по ссылке внутри нижнего фрейма
    page.frame("frame-bottom").click(elms.BOTTOM_FRAME_LINK)
    page.frame("frame-bottom").wait_for_load_state("networkidle")  # Ждём перезагрузки фрейма после клика

    # 5. Проверка содержимого вне фреймов (noframes)
    assert page.locator(elms.NOFRAMES_CONTENT).is_visible(), \
        "Элемент <noframes> не отображается"

    # 6. Фиксация результата
    allure.attach(
        f"Фреймы загружены: верхний и нижний\n"
        f"Элементы внутри фреймов доступны\n"
        f"Ссылки внутри фреймов кликабельны\n"
        f"Элемент <noframes> виден",
        name="Детали проверки Nested Frames",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/nested_frames_page.png")
    allure.attach.file(
        "./screenshots/nested_frames_page.png",
        name="Nested Frames Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )