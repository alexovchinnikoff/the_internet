# tests/ui/test_vis_diff_page_open.py
import allure
from playwright.sync_api import Page
from pages.vis_diff_page import VisDiffPageElms

@allure.feature("Visual Differences")
@allure.story("Проверка визуальных изменений карточки")
@allure.title("Тест: Переключение визуальных вариантов карточки")
def test_visual_differences(page: Page):
    elms = VisDiffPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/visual_diff")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка списка вариантов изменений
    assert page.locator(elms.VARIANTS_LIST).is_visible(), "Список вариантов не виден"

    variant_links = [
        elms.BASELINE_LINK,
        elms.SHIFT_LINK,
        elms.COLOR_LINK,
        elms.FONT_LINK,
        elms.HIDE_LOGO_LINK,
        elms.TYPO_LINK,
    ]

    for link in variant_links:
        assert page.locator(link).is_visible(), f"Ссылка варианта не видна: {link}"

    # 4. Проверка базовой карточки (baseline)
    assert page.locator(elms.CARD).is_visible(), "Карточка не видна"
    assert page.locator(elms.CARD_LOGO).is_visible(), "Логотип не виден"
    assert page.text_content(elms.CARD_TITLE) == "Sign up for our newsletter", "Заголовок карточки некорректен"
    assert page.text_content(elms.CARD_TEXT) == "One email a month with new examples. No spam.", "Текст карточки некорректен"
    assert page.locator(elms.EMAIL_LABEL).is_visible(), "Метка email не видна"
    assert page.locator(elms.EMAIL_INPUT).is_visible(), "Поле email не видно"
    assert page.locator(elms.CARD_BUTTON).is_visible(), "Кнопка подписки не видна"

    # 5. Проверка индикатора изменений (в baseline — «none»)
    active_changes_text = page.text_content(elms.ACTIVE_CHANGES)
    assert active_changes_text == "Changes: none", f"Индикатор изменений некорректен: {active_changes_text}"

    # 6. Сценарий: Переход на вариант со сдвигом кнопки
    page.click(elms.SHIFT_LINK)
    page.wait_for_load_state("networkidle")

    button_style = page.locator(elms.CARD_BUTTON).get_attribute("style")
    assert "left: 10px" in button_style, f"Кнопка не сдвинута на 10px: {button_style}"

    # 7. Сценарий: Переход на вариант с изменённым цветом кнопки
    page.goto("https://the-internet.herokuapp.com/visual_diff?color=red")
    page.wait_for_load_state("networkidle")

    button_background = page.locator(elms.CARD_BUTTON).get_attribute("style")
    assert "background-color: red" in button_background, f"Цвет кнопки не изменился: {button_background}"

    # 8. Сценарий: Переход на вариант с большим шрифтом
    page.goto("https://the-internet.herokuapp.com/visual_diff?font=large")
    page.wait_for_load_state("networkidle")

    title_font_size = page.locator(elms.CARD_TITLE).evaluate("element => window.getComputedStyle(element).fontSize")
    assert title_font_size > "16px", f"Шрифт заголовка не увеличен: {title_font_size}"

    # 9. Сценарий: Переход на вариант без логотипа
    page.goto("https://the-internet.herokuapp.com/visual_diff?hide_logo=true")
    page.wait_for_load_state("networkidle")

    assert not page.locator(elms.CARD_LOGO).is_visible(), "Логотип должен быть скрыт"

    # 10. Сценарий: Переход на вариант с опечаткой в заголовке
    page.goto("https://the-internet.herokuapp.com/visual_diff?typo=true")
    page.wait_for_load_state("networkidle")

    typo_title = page.text_content(elms.CARD_TITLE)
    assert typo_title != "Sign up for our newsletter", f"Опечатка не появилась: {typo_title}"

    # 11. Фиксация результата
    allure.attach(
        f"Базовая карточка проверена\n"
        f"Индикатор изменений: {active_changes_text}\n"
        f"Варианты со сдвигом, цветом, шрифтом, скрытием логотипа и опечаткой работают корректно",
        name="Детали проверки Visual Differences",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/vis_diff_page.png")
    allure.attach.file(
        "./screenshots/vis_diff_page.png",
        name="Visual Differences Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )