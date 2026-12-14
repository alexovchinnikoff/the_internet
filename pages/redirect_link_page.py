# pages/redirect_link_page.py

class RedirectLinkPageElms:
        # --- Заголовок страницы ---
        HEADER = "//h3[contains(text(), 'Redirection')]"

        # --- Описание страницы ---
        DESCRIPTION = "//p[contains(text(), 'This is separate from directly returning a redirection status code')]"

        # --- Ссылка для триггера редиректа ---
        REDIRECT_LINK = "//a[@id='redirect' and @href='redirect']"

        # --- Вспомогательные элементы страницы ---
        SKIP_LINK = "//a[@class='skip-link']"
        HOME_LINK = "//a[@class='home-link']"
        FOOTER = "//div[@id='page-footer']"


class RadioButtonsPage:
    url = "https://the-internet.herokuapp.com/redirector"