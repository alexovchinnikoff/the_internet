# tests/ui/test_vis_diff_changes_stat.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.vis_diff_page import VisDiffPage, VisDiffPageElms


@allure.feature("Visual Differences — Форма")
@allure.story("Взаимодействие с формой карточки")
@allure.title("Тест: Заполнение формы и клик по кнопке"
@allure.feature("Visual Differences — Валидация")
@allure.story("Проверка валидации поля email")
@allure.title("Тест: Валидация поля email")
@allure.feature("Visual Differences — Состояние изменений")
@allure.story("Изменение статуса активных изменений")
@allure.title("Тест: Изменение статуса активных изменений")
def test_vis_diff_changes_stat(page: Page):
    user = User(page)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_VISDIFF)
    page.wait_for_load_state("networkidle")

    elms = VisDiffPageElms()
    active_changes = page.locator(elms.ACTIVE_CHANGES)

    with allure.step("Проверка начального статуса"):
        initial_status = active_changes.text_content()
        assert "none" in initial_status.lower(), f"Начальный статус некорректен: {initial_status}"

    with allure.step("Эмулируем внесение изменений"):
        # Здесь нужно имитировать изменение контента (например, через JS)
        page.evaluate("""() => {
            document.querySelector('[data-testid="card-content"]').innerHTML = 'New content';
        }""")
        page.wait_for_timeout(500)

    with allure.step("Проверка статуса после изменений"):
        updated_status = active_changes.text_content()
        assert "active" in updated_status.lower() or "changes" in updated_status.lower(), \
            f"Статус не обновился после изменений: {updated_status}"