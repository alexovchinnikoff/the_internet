# pages/canvas_page.py

class CanvasPageElms:
    HEADER = "xpath=//h3[contains(text(), 'Canvas')]"
    DESCRIPTION = "//div[@class='example']/p[contains(text(), 'Click inside the canvas')]"


class CanvasPage:
    url = "https://the-internet.herokuapp.com/canvas"