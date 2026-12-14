# pages/live_updates_page.py

class LiveUpdatesPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Live Updates')]"
    DESCRIPTION = "//p[contains(text(), 'The server pushes updates to the page with Server-Sent Events')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"

    # --- Кнопка запуска обновлений ---
    START_BUTTON = "//button[@id='start' and @class='button']"

    # --- Статус соединения ---
    CONNECTION_STATUS = "//p[@id='connection' and @role='status']"

    # --- Контейнер для обновлений ---
    UPDATES_LIST = "//ul[@id='updates']"

    # --- Отдельный элемент обновления ---
    UPDATE_ITEM = "//li[@class='update' and @data-id='{}']"  # Шаблон с ID события
    ALL_UPDATE_ITEMS = "//li[@class='update']"  # Все элементы списка
    LAST_UPDATE_ITEM = "(//li[@class='update'])[last()]"  # Последний элемент

    # --- Локаторы для проверки конкретных состояний ---
    NOT_CONNECTED_STATUS = "//p[@id='connection' and text()='Not connected']"
    CONNECTING_STATUS = "//p[@id='connection' and text()='Connecting...']"
    CONNECTED_STATUS = "//p[@id='connection' and contains(text(), 'Connected, waiting for updates')]"
    DONE_STATUS = "//p[@id='connection' and contains(text(), 'Done: the server sent all updates')]"
    CONNECTION_CLOSED_STATUS = "//p[@id='connection' and text()='Connection closed']"


class LiveUpdatesPage:
    url = "https://the-internet.herokuapp.com/live_updates"