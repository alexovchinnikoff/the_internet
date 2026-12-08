# pages/horizon_slider_page.py
class HorizonSliderPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Horizontal Slider')]"

    # --- Описание функциональности ---
    # ИСПРАВЛЕНО: текст находится в h4, а не в p
    DESCRIPTION = "//h4[@class='subheader'][contains(text(), 'Set the focus on the slider (by clicking on it) and use the arrow keys to move it right and left.')]"

    # --- Контейнер слайдера ---
    SLIDER_CONTAINER = "//div[@class='sliderContainer']"

    # --- Сам слайдер (input type="range") ---
    # Поиск по типу range надежнее, чем по комбинации type и value
    SLIDER = "//div[@class='sliderContainer']//input[@type='range']"

    # --- Значение слайдера (отображается справа) ---
    SLIDER_VALUE = "//span[@id='range']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class HorizonSliderPage:
    url = "https://the-internet.herokuapp.com/horizontal_slider"