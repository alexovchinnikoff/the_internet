# pages/jquery_ui_menus_page.py
class JqueryUiMenusPageElms:
    # --- Заголовок страницы ---
    # ИСПРАВЛЕНО: Текст в HTML: "JQueryUI - Menu", а не "JQuery UI Menus"
    HEADER = "//h3[contains(text(), 'JQueryUI - Menu')]"

    # --- Корневой контейнер меню (jQuery UI Widget) ---
    # Это основной элемент, к которому применен плагин .menu()
    MENU_ROOT = "//ul[@id='menu']"

    # --- Пункты верхнего уровня (Level 1) ---
    ITEM_DISABLED = "//ul[@id='menu']/li[.//a[contains(text(), 'Disabled')]]"
    ITEM_ENABLED = "//ul[@id='menu']/li[.//a[contains(text(), 'Enabled')]]"

    # --- Пункты второго уровня (Level 2) ---
    # Ссылки внутри подменю "Enabled"
    ITEM_DOWNLOADS = "//ul[@id='menu']//li[.//a[contains(text(), 'Downloads')]]"
    ITEM_BACK_TO_JQUERY = "//ul[@id='menu']//li[.//a[contains(text(), 'Back to JQuery UI')]]"

    # --- Пункты третьего уровня (Level 3) ---
    # Файлы для скачивания внутри Downloads
    ITEM_PDF = "//ul[@id='menu']//li[.//a[contains(text(), 'PDF')]]"
    ITEM_CSV = "//ul[@id='menu']//li[.//a[contains(text(), 'CSV')]]"
    ITEM_EXCEL = "//ul[@id='menu']//li[.//a[contains(text(), 'Excel')]]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class JqueryUiMenusPage:
    url = "https://the-internet.herokuapp.com/jqueryui/menu"