# tests/ui/test_geoloc_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.geoloc_page import GeolocPageElms, GeolocPage


@allure.feature("Geolocation")
@allure.story("Проверка работы геолокации")
@allure.title("Тест: Получение координат и ссылка на карту")
def test_geolocation_flow(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_GEOLOC)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = GeolocPageElms()

    # 1. Переход на страницу
    page.goto(GeolocPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Geolocation' не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния кнопки
    btn = page.locator(elms.GET_LOCATION_BTN)
    assert btn.is_visible(), "Кнопка 'Where am I?' не видна"
    assert btn.is_enabled(), "Кнопка должна быть активна"

    # 4. Клик по кнопке
    btn.click()

    # 5. Ожидание появления результатов
    # Ждем, пока блок результатов обновится (появится div с id='lat-value')
    page.locator(elms.LATITUDE_VALUE).wait_for(state="visible", timeout=10000)

    # В реальном браузере здесь появятся координаты.
    # В headless/CI режиме вместо координат может быть сообщение об ошибке или null.
    # Мы проверяем, что структура появилась.

    lat_val = page.locator(elms.LATITUDE_VALUE).inner_text()
    long_val = page.locator(elms.LONGITUDE_VALUE).inner_text()

    # 6. Проверка наличия ссылки на карту
    map_link = page.locator(elms.MAP_LINK)
    assert map_link.is_visible(), "Ссылка на карту не появилась"

    # Проверяем, что в ссылке есть координаты (даже если они фейковые или null)
    href = map_link.get_attribute("href")
    assert href is not None, "У ссылки отсутствует атрибут href"
    assert "q=" in href, "Ссылка должна содержать параметр q для координат"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Формирование отчета
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (элементы геолокации найдены)\n"
        f"Широта: {lat_val}\n"
        f"Долгота: {long_val}\n"
        f"Ссылка на карту: {href}",
        name="Детали проверки геолокации",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/geoloc_page.png")
    allure.attach.file(
        "./screenshots/geoloc_page.png",
        name="Geolocation Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )