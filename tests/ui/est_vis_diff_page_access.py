# tests/ui/test_vis_diff_page_open.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPage, VisDiffPageElms


@allure.feature("Visual Differences — Полный тест")
@allure.story("Полная проверка открытия страницы Visual Differences")
@allure.title("Тест: Полный чек открытия страницы Visual Differences с скриншотом")
@allure.description(
    "Полный тест открытия страницы Visual Differences, включая:\n"
    "1. Навигацию.\n"
    "2. Проверку URL.\n"
    "3. Проверку всех базовых элементов.\n"
    "4. Проверку базового состояния.\n"
    "5. Фиксацию результатов и скриншот."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Visual Differences — Доступность")
@allure.story("Проверка доступности страницы")
@allure.title("Тест: Проверка доступности (a11y)")
def test_vis_diff_accessibility(page: Page):
    user = User(page)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_VISDIFF)
    page.wait_for_load_state("networkidle")

    elms = VisDiffPageElms()

    # Проверка aria-label у кнопки
    button_label = page.locator(elms.CARD_BUTTON).get_attribute("aria-label")
    assert button_label is not None, "У кнопки отсутствует aria-label"

    # Проверка tab-index
    assert page.locator(elms.EMAIL_INPUT).get_attribute("tabindex") == "1"
    assert page.locator(elms.CARD_BUTTON).get_attribute("tabindex") == "2"

    # Проверка навигации с клавиатуры
    page.keyboard.press("Tab")
    page.wait_for_selector(elms.EMAIL_INPUT, state="focused")