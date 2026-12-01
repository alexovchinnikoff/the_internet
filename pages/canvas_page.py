# pages/canvas_page.py
class CanvasPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Broken Images')]"
    PAGE_TEXT = "//p[contains(text(), 'Click inside the canvas to draw a dot.')]"


class CanvasPage:
    url = "https://the-internet.herokuapp.com/canvas"