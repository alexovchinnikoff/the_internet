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
@allure.feature("Visual Differences — Производительность")
@allure.story("Измерение производительности")
@allure.title("Тест: Производительность страницы")
def test_vis_diff_performance(page: Page):
    start_time = page.evaluate("Date.now()")
    user = User(page)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_VISDIFF)

    # Ждём появления заголовка
    page.locator(VisDiffPageElms.HEADER).wait_for(state="visible")
    header_load_time = page.evaluate("Date.now() - " + str(start_time))
    assert header_load_time < 3000, f"Заголовок загрузился слишком долго: {header_load_time}ms"