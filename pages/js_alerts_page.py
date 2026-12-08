# pages/js_alerts_page.py
class JsAlertsPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'JavaScript Alerts')]"

    # --- Кнопки вызова алертов ---
    # Используем поиск по тексту внутри кнопки или атрибуту onclick для надежности
    BTN_JS_ALERT = "//button[contains(@onclick, 'jsAlert()')]"
    BTN_JS_CONFIRM = "//button[contains(@onclick, 'jsConfirm()')]"
    BTN_JS_PROMPT = "//button[contains(@onclick, 'jsPrompt()')]"

    # Альтернативные локаторы (по тексту на кнопке)
    BTN_JS_ALERT_TEXT = "//button[contains(text(), 'Click for JS Alert')]"
    BTN_JS_CONFIRM_TEXT = "//button[contains(text(), 'Click for JS Confirm')]"
    BTN_JS_PROMPT_TEXT = "//button[contains(text(), 'Click for JS Prompt')]"

    # --- Область результата (лог) ---
    # Элемент, куда выводится результат работы JS-функции log()
    RESULT_LOG = "//p[@id='result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class JsAlertsPage:
    url = "https://the-internet.herokuapp.com/javascript_alerts"