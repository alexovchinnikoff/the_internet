# pages/entry_ad_page.py
class EntryAdPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Entry Ad')]"
    DESCRIPTION = "//p[contains(text(), 'Displays an ad on page load.')]"

    # --- Элементы управления рекламой ---
    RE_ENABLE_LINK = "//a[@id='restart-ad']"  # Ссылка для повторного запуска рекламы

    # --- Модальное окно (Ad Modal) ---
    MODAL_CONTAINER = "//div[@id='modal']"  # Контейнер модалки (изначально скрыт: display:none)
    MODAL_UNDERLAY = "//div[@id='modal']//div[@class='underlay']"  # Фон затемнения (overlay)
    MODAL_WINDOW = "//div[@id='modal']//div[@class='modal']"  # Само окно модалки
    MODAL_TITLE = "//div[@id='modal']//h3[contains(text(), 'This is a modal window')]"  # Заголовок модалки
    MODAL_BODY = "//div[@id='modal']//div[@class='modal-body']"  # Текст тела модалки
    MODAL_CLOSE_BTN = "//div[@id='modal']//div[@class='modal-footer']//p[contains(text(), 'Close')]"  # Кнопка закрытия

    # --- Вспомогательные элементы страницы ---
    MAIN_CONTENT = "//div[@class='example']"  # Основной контент страницы
    PAGE_FOOTER = "//div[@id='page-footer']"  # Футер страницы


class EntryAdPage:
    url = "https://the-internet.herokuapp.com/entry_ad"