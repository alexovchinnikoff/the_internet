# pages/cook_cons_page.py

class CookConsPageElms:
    # Заголовок и описание
    HEADER = "//h3[contains(text(), 'Cookie Consent')]"
    DESCRIPTION = "//p[contains(text(), 'A cookie banner covers the bottom of the page until you make a choice.')]"

    # Статус согласия (показывает, какие куки разрешены)
    CONSENT_STATUS = "//p[@id='consent-status']"
    STATUS_BLOCKED = "//p[@id='consent-status'][contains(text(), 'blocked')]"
    STATUS_ACCEPTED = "//p[@id='consent-status'][contains(text(), 'accepted')]"
    STATUS_NECESSARY_ONLY = "//p[@id='consent-status'][contains(text(), 'necessary')]"

    # Ссылка для сброса выбора
    RESET_LINK = "//a[@id='reset-consent' and @href='/cookie_consent/reset']"

    # Баннер согласия (появляется при первом заходе)
    COOKIE_BANNER = "//div[@id='cookie-banner']"


class CookConsPage:
    url = "https://the-internet.herokuapp.com/cookie_consent"