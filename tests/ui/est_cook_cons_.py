def test_cookie_consent_reset(page: Page):
    page.goto(CookConsPage.url)
    page.wait_for_load_state("networkidle")

    elms = CookConsPageElms()

    with allure.step("1. Проверяем начальное состояние"):
        assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"
        assert page.locator(elms.DESCRIPTION).is_visible(), "Описание не видно"
        assert page.locator(elms.STATUS_BLOCKED).is_visible(), "Статус 'blocked' не отображается"

    with allure.step("2. Сбрасываем выбор куки"):
        page.locator(elms.RESET_LINK).click()
        page.wait_for_timeout(1000)  # Ждём обновления статуса

    with allure.step("3. Проверяем, что статус вернулся к заблокированному"):
        assert page.locator(elms.STATUS_BLOCKED).is_visible(), "После сброса статус не стал 'blocked'"

    with allure.step("4. Проверяем наличие баннера"):
        banner_visible = page.locator(elms.COOKIE_BANNER).is_visible()
        assert banner_visible, "Баннер согласия не появился после сброса"