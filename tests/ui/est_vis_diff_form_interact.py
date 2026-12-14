# tests/ui/test_vis_diff_form_interact.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPage, VisDiffPageElms


@allure.feature("Visual Differences — Форма")
@allure.story("Взаимодействие с формой карточки")
@allure.title("Тест: Заполнение формы и клик по кнопке"
def test_vis_diff_form_interaction(page: Page):
    user = User(page)

    # Навигация (можно вынести в фикстуру, но пока оставляем для ясности)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_VISDIFF)
    page.wait_for_load_state("networkidle")

    elms = VisDiffPageElms()
    email_input = page.locator(elms.EMAIL_INPUT)
    card_button = page.locator(elms.CARD_BUTTON)

    with allure.step("Ввод корректного email"):
        email_input.fill("test@example.com")

    with allure.step("Проверка активации кнопки"):
        assert card_button.is_enabled(), "Кнопка должна стать активной после ввода email"

    with allure.step("Клик по кнопке"):
        card_button.click()
        page.wait_for_timeout(1000)  # Даём время на реакцию интерфейса

    allure.attach("Форма заполнена и кнопка нажата", name="Результат взаимодействия", attachment_type=allure.attachment_type.TEXT)