# pages/frames_page.py
class FramesPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Frames')]"

    # --- Контейнер контента ---
    CONTENT_CONTAINER = "//div[@id='content']/div[@class='example']"

    # --- Ссылки на подразделы (Целевые элементы для перехода) ---
    LINK_NESTED_FRAMES = "//a[contains(@href, '/nested_frames')]"
    LINK_IFRAME = "//a[contains(@href, '/iframe')]"

    # --- Альтернативные локаторы (по тексту ссылки) ---
    # Используются, если нужно проверить наличие конкретного текста
    TEXT_NESTED_FRAMES = "//a[contains(text(), 'Nested Frames')]"
    TEXT_IFRAME = "//a[contains(text(), 'iFrame')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class FramesPage:
    url = "https://the-internet.herokuapp.com/frames"