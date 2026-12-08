# pages/js_onload_event_err_page.py
class JsOnloadEventErrPageElms:
    # --- Основной контент страницы ---
    # ИСПРАВЛЕНО: ищем параграф с описанием ошибки, так как заголовка <h3> нет
    CONTENT = "//p[contains(text(), 'This page has a JavaScript error in the onload event.')]"

    # --- Тело страницы ---
    BODY = "//body"

    # --- Вспомогательные элементы (могут быть добавлены при изменении структуры) ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"


class JsOnloadEventErrPage:
    url = "https://the-internet.herokuapp.com/javascript_error_on_load"