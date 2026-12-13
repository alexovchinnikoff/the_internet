# tests/ui/test_resp_lay_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.resp_lay_page import RespLayPageElms

@allure.feature("Responsive Layout")
@allure.story("Проверка адаптивного макета и навигации")
@allure.title("Тест: Адаптивная навигация и расположение карточек")
def test_responsive_layout(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_RESPLAY)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = RespLayPageElms()

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    assert page.locator(elms.BRAND_NAME).is_visible(), "Название бренда не видно"
    assert not page.locator(elms.SITE_NAV).is_visible(), "Навигация видна в десктоп‑режиме"
    assert page.locator(elms.MENU_TOGGLE).is_visible(), "Кнопка меню не видна"
    assert page.locator(elms.LAYOUT_NAME).text_content() == "desktop", "Индикатор макета некорректен"

    # 4. Сценарий: Переключение меню в мобильном режиме
    # Уменьшаем размер окна (имитируем мобильный режим)
    page.set_viewport_size({"width": 600, "height": 800})

    # Проверяем, что меню стало кнопкой
    assert page.locator(elms.MENU_TOGGLE).is_visible()
    assert page.locator(elms.SITE_NAV).is_hidden()

    # Кликаем по кнопке меню
    page.click(elms.MENU_TOGGLE)
    assert page.locator(elms.SITE_NAV).is_visible(), "Меню не открылось после клика"

    # Кликаем по пункту навигации
    page.click(elms.PRODUCTS_LINK)
    page.wait_for_timeout(500)  # Ждём обновления результата
    nav_result = page.text_content(elms.NAV_RESULT)
    assert "Products" in nav_result, f"Результат клика некорректен: {nav_result}"

    # 5. Сценарий: Проверка расположения карточек
    # В десктоп‑режиме — 3 колонки
    page.set_viewport_size({"width": 1200, "height": 800})  # Возвращаем десктоп
    card_1_style = page.locator(elms.CARD_1).get_attribute("style")
    assert "grid-column" in card_1_style, "Карточки не расположены в сетке (десктоп)"

    # В мобильном режиме — одна колонка
    page.set_viewport_size({"width": 400, "height": 800})
    assert page.locator(elms.LAYOUT_NAME).text_content() == "mobile", "Индикатор макета не обновился"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"Начальный макет: desktop\n"
        f"Мобильный макет: mobile\n"
        f"Меню открывается по клику: ✅\n"
        f"Карточки перестраиваются: ✅\n"
        f"Результат клика по меню: {nav_result}",
        name="Детали проверки Responsive Layout",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/resp_lay_page.png")
    allure.attach.file(
        "./screenshots/resp_lay_page.png",
        name="Responsive Layout Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )