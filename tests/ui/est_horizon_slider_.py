# tests/ui/test_horizon_slider_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.horizon_slider_page import HorizonSliderPageElms, HorizonSliderPage


@allure.feature("Horizontal Slider")
@allure.story("Проверка работы слайдера")
@allure.title("Тест: Перемещение слайдера и проверка значения")
def test_horizontal_slider_interaction(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_HORIZONSLIDER)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = HorizonSliderPageElms()

    # 1. Переход на страницу
    page.goto(HorizonSliderPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    slider = page.locator(elms.SLIDER)
    slider_value = page.locator(elms.SLIDER_VALUE)

    assert slider.is_visible(), "Слайдер не виден"
    assert slider_value.is_visible(), "Поле значения не видно"
    assert slider_value.inner_text() == "0", "Начальное значение должно быть 0"

    # 4. Взаимодействие со слайдером
    # Вариант А: Использование drag_to (самый надежный для UI тестов)
    # Находим конечную точку слайдера (правый край контейнера)
    container = page.locator(elms.SLIDER_CONTAINER)
    container_box = container.bounding_box()
    slider_box = slider.bounding_box()

    # Вычисляем координаты для перетаскивания в крайнее правое положение
    # Примечание: drag_to работает с относительными координатами внутри элемента
    # Но проще использовать метод press для стрелок, если drag_to ведет себя странно на разных ОС

    # Попробуем метод press (стрелки) - это нативно для range input
    slider.press("ArrowRight")
    slider.press("ArrowRight")
    slider.press("ArrowRight")
    slider.press("ArrowRight")
    slider.press("ArrowRight")  # 5 шагов * 0.5 = 2.5

    # Ждем обновления значения (JS обрабатывает onchange)
    page.wait_for_timeout(500)

    # 5. Проверка результата
    current_val_text = slider_value.inner_text()
    assert current_val_text != "0", "Значение не должно оставаться 0 после нажатия стрелок"

    # Можно проверить конкретное значение, если логика предсказуема
    # В данном случае мы просто проверяем, что оно изменилось
    print(f"✅ Значение слайдера изменилось на: {current_val_text}")

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Начальное значение: 0\n"
        f"Конечное значение: {current_val_text}\n"
        f"Статус: УСПЕХ",
        name="Детали проверки слайдера",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/horizon_slider_page.png")
    allure.attach.file(
        "./screenshots/horizon_slider_page.png",
        name="Horizontal Slider Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )