# tests/ui/test_hovers_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.hovers_page import HoversPageElms, HoversPage

@allure.feature("Hovers")
@allure.story("Проверка всплывающих подписей при наведении")
@allure.title("Тест: Наведение на аватары и проверка подписей")
def test_hover_over_avatars(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_HOVERS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = HoversPageElms()

    # 1. Переход на страницу
    page.goto(HoversPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Hovers' не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Описание не видно"

    # 3. Проверка количества аватаров
    avatars = page.locator(elms.FIGURE_CONTAINERS)
    avatar_count = avatars.count()
    assert avatar_count == 3, f"Ожидалось 3 аватара, но найдено {avatar_count}"

    # 4. Проверка появления подписи при наведении (на первом аватаре)
    first_avatar = page.locator(elms.FIGURE_CONTAINERS).first
    caption = page.locator(elms.FIGCAPTION).first

    # Изначально подпись скрыта
    assert not caption.is_visible(), "Подпись должна быть скрыта до наведения"

    # Наводим курсор на аватар
    first_avatar.hover()

    # Ждём появления подписи
    caption.wait_for(state="visible", timeout=3000)

    # Проверяем, что подпись появилась
    assert caption.is_visible(), "Подпись не появилась при наведении"

    # 5. Проверяем содержимое подписи
    user_name = page.locator(elms.USER_NAME).inner_text()
    profile_link = page.locator(elms.PROFILE_LINK)

    assert user_name == "name: user1", f"Ожидалось 'name: user1', но получено: {user_name}"
    assert profile_link.is_visible(), "Ссылка 'View profile' не видна"
    assert "View profile" in profile_link.inner_text(), "Текст ссылки некорректен"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Количество аватаров: {avatar_count}\n"
        f"Имя пользователя: {user_name}\n"
        f"Ссылка 'View profile' видна: {profile_link.is_visible()}\n"
        f"Статус теста: УСПЕХ",
        name="Детали проверки всплывающих подписей",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/hovers_page.png")
    allure.attach.file(
        "./screenshots/hovers_page.png",
        name="Hovers Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )