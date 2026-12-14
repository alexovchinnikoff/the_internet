# pages/nested_frames_page.py

class NestedFramesPageElms:
    # --- Элементы frameset-контейнера ---
    FRAMESET = "//frameset"
    FRAME_TOP = "//frame[@name='frame-top']"
    FRAME_BOTTOM = "//frame[@name='frame-bottom']"

    # --- Содержимое верхнего фрейма (frame-top) ---
    TOP_FRAME_CONTENT = "//body"  # Корневой элемент содержимого верхнего фрейма
    TOP_FRAME_LINK = "//a[contains(text(), 'Top Frame Link')]"  # Пример ссылки в верхнем фрейме
    TOP_FRAME_PARAGRAPH = "//p[contains(text(), 'This is content in the top frame')]"

    # --- Содержимое нижнего фрейма (frame-bottom) ---
    BOTTOM_FRAME_CONTENT = "//body"  # Корневой элемент содержимого нижнего фрейма
    BOTTOM_FRAME_LINK = "//a[contains(text(), 'Bottom Frame Link')]"  # Пример ссылки в нижнем фрейме
    BOTTOM_FRAME_PARAGRAPH = "//p[contains(text(), 'This is content in the bottom frame')]"

    # --- Вспомогательные элементы (вне фреймов) ---
    NOFRAMES_CONTENT = "//noframes"


class NestedFramesPage:
    url = "https://the-internet.herokuapp.com/nested_frames"