# pages/drag_drop_page.py

class DragNDropPageElms:
    HEADER = "//div[@class='example']/h3[contains(text(), 'Drag and Drop')]"
    DRAG_TARGET_LEFT = "//div[@class='column'][@id='column-a']"  # Контейнер‑цель слева
    DRAG_TARGET_RIGHT = "//div[@class='column'][@id='column-b']"  # Контейнер‑цель справа
    ALL_DRAG_CONTAINERS = "//div[@class='column']"  # Все контейнеры для перетаскивания


class DragNDropPage:
    url = "https://the-internet.herokuapp.com/drag_and_drop"