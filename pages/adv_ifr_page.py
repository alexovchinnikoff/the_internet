# pages/adv_ifr_page.py

class AdvIfrPageElms:
    # Элементы страницы (вне iframe)
    HEADER = "//h3[contains(text(), 'Advanced Iframes')]"
    DESCRIPTION = "//p[contains(text(), 'Three kinds of iframes that need more than a plain frame switch.')]"
    MESSAGE_LOG = "//p[@id='message-log']"
    PARENT_ACCESS = "//p[@id='parent-access']"
    GITHUB_LINK = "//nav//a[img/@src='/img/forkme_right_sauce.svg']"
    SKIP_LINK = "//a[@class='skip-link']"

    # Контейнеры iframe (используем CSS‑селекторы — они быстрее и стабильнее)
    FRAME_SANDBOXED = "#sandboxed-frame"
    FRAME_SRCDOC = "#srcdoc-frame"
    SHADOW_HOST = "//frame-host[@id='frame-host']"
    SHADOW_FRAME = "#shadow-frame"

    # универсальные локаторы для кнопок
    BUTTON_OFF = "//button[@id='send-message' and contains(text(), 'Send a message to the page')]"
    BUTTON_ON = "//button[@id='send-message' and contains(text(), 'Message sent')]"

    # Элементы внутри srcdoc iframe
    SRCDOC_TEXT = "//p[@id='srcdoc-text']"
    SRCDOC_INPUT = "//input[@id='srcdoc-input' and @placeholder='Type here']"

class AdvIfrPage:
    url = "https://the-internet.herokuapp.com/iframes_advanced/"