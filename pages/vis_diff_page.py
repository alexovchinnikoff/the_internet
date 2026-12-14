# pages/vis_diff_page.py

class VisDiffPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Visual Differences')]"
    DESCRIPTION = "//p[contains(text(), 'Without parameters this card is the baseline')]"

    # --- Список вариантов изменений ---
    VARIANTS_LIST = "//ul[@id='variants']"
    BASELINE_LINK = "//a[@href='/visual_diff']"
    SHIFT_LINK = "//a[contains(@href, '?shift=10')]"
    COLOR_LINK = "//a[contains(@href, '?color=red')]"
    FONT_LINK = "//a[contains(@href, '?font=large')]"
    HIDE_LOGO_LINK = "//a[contains(@href, '?hide_logo=true')]"
    TYPO_LINK = "//a[contains(@href, '?typo=true')]"

    # --- Карточка и её элементы ---
    CARD = "//div[@id='card']"
    CARD_LOGO = "//img[@id='card-logo']"
    CARD_TITLE = "//h4[@id='card-title']"
    CARD_TEXT = "//p[@id='card-text']"
    EMAIL_LABEL = "//label[@for='card-email']"
    EMAIL_INPUT = "//input[@id='card-email' and @type='email']"
    CARD_BUTTON = "//button[@id='card-button' and @type='button']"

    # --- Индикатор активных изменений ---
    ACTIVE_CHANGES = "//p[@id='active-changes']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class VisDiffPage:
    url = "https://the-internet.herokuapp.com/websocket"