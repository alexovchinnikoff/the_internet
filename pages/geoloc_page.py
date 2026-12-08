# pages/geoloc_page.py
class GeolocPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Geolocation')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//p[@id='demo'][contains(text(), 'Click the button to get your current latitude and longitude')]"

    # --- Элементы управления (Действие) ---
    # ИСПРАВЛЕНО: Ищем по тексту кнопки, а не по onclick. Это намного стабильнее.
    GET_LOCATION_BTN = "//button[contains(text(), 'Where am I?')]"

    # --- Результаты (появляются после клика) ---
    # Блок с результатами (заменяет текст в #demo)
    RESULT_BLOCK = "//div[@id='content']//p[@id='demo']"

    # Конкретные значения координат
    LATITUDE_VALUE = "//div[@id='lat-value']"
    LONGITUDE_VALUE = "//div[@id='long-value']"

    # Ссылка на карту (генерируется динамически)
    MAP_LINK = "//div[@id='map-link']/a"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class GeolocPage:
    url = "https://the-internet.herokuapp.com/geolocation"