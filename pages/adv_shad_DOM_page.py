# pages/adv_shad_DOM_page.py

class AdvShadDOMPageElms:
    # Заголовок и описание страницы
    HEADER = "//h3[contains(text(), 'Advanced Shadow DOM')]"
    DESCRIPTION = "//p[contains(text(), 'Shadow roots inside shadow roots, a closed shadow root, slots, and a custom element that is part of a form.')]"

    # Контейнеры кастомных элементов
    OUTER_CARD = "//outer-card[@id='outer-card']"
    CLOSED_CARD = "//closed-card[@id='closed-card']"
    SLOT_CARD = "//slot-card[@id='slot-card']"

    # Кнопка внутри nested shadow roots (упрощённый локатор)
    CARD_BUTTON = "button#inner-button"

    # Сообщение о клике
    AFTER_CLICK = "//p[@id='nested-result']"

    # Поле ввода в closed shadow root
    FIELD = "//input[@id='closed-input']"

    # Слоты: ищем контент, а не тег <slot>
    SLOT_TITLE_CONTENT = "//span[@slot='title']"  # Элемент, который подаётся в слот title
    SLOT_BODY_CONTENT = "//span[@slot='body']"  # Элемент, который подаётся в слот body

    # Элементы формы
    FIELD_NAME = "//input[@type='text' and @id='name']"
    SUBMIT_BUTTON = "//button[@type='submit' and contains(text(), 'Submit')]"
    FORM_RESULT = "//p[@id='form-result']"

    # Звёздные рейтинги
    STAR_1 = "//button[@type='button' and @id='star-1']"
    STAR_2 = "//button[@type='button' and @id='star-2']"
    STAR_3 = "//button[@type='button' and @id='star-3']"
    STAR_4 = "//button[@type='button' and @id='star-4']"
    STAR_5 = "//button[@type='button' and @id='star-5']"

    RATING_ELM = "//star-rating[@id='rating']"


class AdvShadDOMPage:
    url = "https://the-internet.herokuapp.com/shadowdom_advanced/"