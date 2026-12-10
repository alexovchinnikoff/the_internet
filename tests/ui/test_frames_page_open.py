# tests/ui/test_frames_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.frames_page import FramesPageElms, FramesPage


@allure.feature("Frames")
@allure.story("Навигация по страницам фреймов")
@allure.title("Тест: Проверка ссылок на странице Frames")
def test_frames_navigation(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FRAMES)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FramesPageElms()

    # 1. Переход на страницу
    page.goto(FramesPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Frames' не виден"

    # 3. Проверка контейнера контента
    container = page.locator(elms.CONTENT_CONTAINER)
    assert container.is_visible(), "Контейнер контента не виден"

    # 4. Проверка наличия ссылок
    assert page.locator(elms.LINK_NESTED_FRAMES).is_visible(), "Ссылка 'Nested Frames' не найдена"
    assert page.locator(elms.LINK_IFRAME).is_visible(), "Ссылка 'iFrame' не найдена"

    # 5. Клик по ссылке 'Nested Frames'
    page.locator(elms.LINK_NESTED_FRAMES).click()

    # Ждем загрузки новой страницы
    page.wait_for_load_state("networkidle")

    # Проверяем, что мы перешли на нужную страницу
    assert "/nested_frames" in page.url, "Неверный URL после перехода"

    # Здесь можно добавить проверку элементов внутри nested_frames
    # Например, поиск фреймов через page.frames()

    # 6. Возврат назад (опционально, для демонстрации навигации)
    page.go_back()
    page.wait_for_load_state("networkidle")

    # 7. Клик по ссылке 'iFrame'
    page.locator(elms.LINK_IFRAME).click()
    page.wait_for_load_state("networkidle")

    assert "/iframe" in page.url, "Неверный URL после перехода на iFrame"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус: УСПЕХ (навигация проверена)",
        name="Детали проверки Frames",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/frames_page.png")
    allure.attach.file(
        "./screenshots/frames_page.png",
        name="Frames Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )