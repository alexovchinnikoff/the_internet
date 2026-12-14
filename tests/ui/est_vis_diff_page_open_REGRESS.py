# tests/ui/test_vis_diff_page_open.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPage, VisDiffPageElms


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Visual Differences — Регрессия")
@allure.story("Полный регрессионный тест")
@allure.title("Тест: Регрессионный чек страницы")
def test_vis_diff_regression(page: Page):
    user = User(page)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_VISDIFF)
    page.wait_for_load_state("networkidle")

    elms = VisDiffPageElms()

    # Проверяем базовые элементы
    assert page.locator(elms.HEADER).is_visible()
    assert page.locator(elms.DESCRIPTION).is_visible()
    assert page.locator(elms.CARD).is_visible()

    # Проверяем форму
    email_input = page.locator(elms.EMAIL_INPUT)
    email_input.fill("regression@test.com")
    assert page.locator(elms.CARD_BUTTON).is_enabled()

    # Проверяем статус изменений
    active_changes = page.locator(elms.ACTIVE_CHANGES)
    assert "none" in active_changes.text_content().lower()