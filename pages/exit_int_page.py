# pages/exit_int_page.py
class ExitIntPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Exit Intent')]"
    DESCRIPTION = "//p[contains(text(), 'Mouse out of the viewport pane and see a modal window appear.')]"

    # --- Элементы модального окна (Ouibounce) ---
    # Контейнер модалки (изначально скрыт: display:none)
    MODAL_CONTAINER = "//div[@id='ouibounce-modal']"

    # Фон затемнения (overlay)
    MODAL_UNDERLAY = "//div[@id='ouibounce-modal']//div[@class='underlay']"

    # Само окно модалки
    MODAL_WINDOW = "//div[@id='ouibounce-modal']//div[@class='modal']"

    # Заголовок внутри модалки
    MODAL_TITLE = "//div[@id='ouibounce-modal']//h3[contains(text(), 'This is a modal window')]"

    # Текст тела модалки
    MODAL_BODY = "//div[@id='ouibounce-modal']//div[@class='modal-body']"

    # Кнопка/Ссылка закрытия (текст "Close" в футере модалки)
    MODAL_CLOSE_BTN = "//div[@id='ouibounce-modal']//div[@class='modal-footer']//p[contains(text(), 'Close')]"

    # Альтернативный способ закрытия: клик по фону (underlay)
    MODAL_CLOSE_BY_OVERLAY = "//div[@id='ouibounce-modal']//div[@class='underlay']"

    # --- Элементы страницы для триггера события ---
    # На этой странице нет специальных элементов для наведения,
    # событие срабатывает при уходе курсора за пределы viewport.
    # Но полезно иметь локатор на основной контент, чтобы убедиться, что страница загружена.
    MAIN_CONTENT = "//div[@class='example']"

    # Футер страницы (иногда используется для проверки, что модалка не перекрыла всю страницу)
    PAGE_FOOTER = "//div[@id='page-footer']"


class ExitIntPage:
    url = "https://the-internet.herokuapp.com/exit_intent"