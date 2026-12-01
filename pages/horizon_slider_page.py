# pages/horizon_slider_page.py
class HorizonSliderPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Horizontal Slider')]"
    PAGE_TEXT = "//p[contains(text(), 'Set the focus on the slider (by clicking on it) and use the arrow keys to move it right and left.')]"
    SLIDER = "//div[@class='sliderContainer']/input[@type='range']"