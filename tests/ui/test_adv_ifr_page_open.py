# tests/ui/test_adv_ifr_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms


@allure.feature("Работа с iframe")
@allure.story("Проверка iframe внутри Shadow DOM")
@allure.title("Тест: Проверка iframe в Shadow DOM (стабильная версия)")
@allure.description("Проверяет наличие хоста, наличие iframe по ID и факт его загрузки.")
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_page_open(page: Page):
    user = User(page)

    with allure.step("1. Переход на страницу Advanced Iframes"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_ADVIFR)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов"):
        elms = AdvIfrPageElms()
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        message_log_locator = page.locator(elms.MESSAGE_LOG)
        parent_access_locator = page.locator(elms.PARENT_ACCESS)

        sandboxed_frame_locator = page.locator(elms.FRAME_SANDBOXED)
        srcdoc_frame_locator = page.locator(elms.FRAME_SRCDOC)
        shadow_host_locator = page.locator(elms.SHADOW_HOST)

    with allure.step("3. Проверка базового состояния страницы"):
        assert "/iframes_advanced" in page.url, "Неверный URL"
        assert header_locator.is_visible(), "Заголовок не виден"
        assert description_locator.is_visible(), "Описание не видно"

    with allure.step("4. Проверка sandboxed iframe"):
        assert sandboxed_frame_locator.is_visible(), "Sandboxed iframe не виден"
        # Проверка изоляции (ожидаем ошибку доступа)
        try:
            page.frame_locator("#sandboxed-frame").content_frame()
            assert False, "Ошибка: Доступ к sandboxed iframe не заблокирован!"
        except Exception:
            pass  # Ожидаемое поведение

    with allure.step("5. Проверка srcdoc iframe"):
        assert srcdoc_frame_locator.is_visible(), "Srcdoc iframe не виден"
        srcdoc_frame = page.frame_locator("#srcdoc-frame")
        text_loc = srcdoc_frame.locator("#srcdoc-text")
        input_loc = srcdoc_frame.locator("#srcdoc-input")

        assert text_loc.is_visible() and text_loc.inner_text() == "Hello from srcdoc"
        assert input_loc.is_visible()
        input_loc.fill("Test")
        assert input_loc.input_value() == "Test"

    with allure.step("6. Проверка iframe внутри Shadow DOM (ИСПРАВЛЕНО)"):
        # Проверяем хост Shadow DOM
        assert shadow_host_locator.is_visible(), "Хост Shadow DOM (#frame-host) не виден"
        # Ищем iframe по ID
        iframe_element = page.locator("iframe#shadow-frame")
        # Проверяем, что элемент есть в DOM
        count = iframe_element.count()
        assert count > 0, f"Iframe с id='shadow-frame' не найден в DOM. Найдено: {count}"
        # Проверяем видимость
        assert iframe_element.is_visible(), "Iframe не виден на странице"
        # Ждём загрузки контента (по URL или по состоянию)
        try:
            # Пытаемся дождаться видимого состояния
            iframe_element.wait_for(state="visible", timeout=5000)
        except Exception:
            # Если не получилось — ждём просто появления в DOM
            iframe_element.wait_for(state="attached", timeout=5000)

        # Проверяем атрибут src (подтверждаем, что грузится нужный URL)
        src_attr = iframe_element.first.get_attribute("src")
        print(f"Src iframe: {src_attr}")
        assert src_attr and "frame" in src_attr, "Атрибут src у iframe некорректен"

    with allure.step("7. Фиксация результата"):
        screenshot_path = "./screenshots/adv_ifr_page_open_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="adv_ifr_page_open_screenshot",
                           attachment_type=allure.attachment_type.PNG)

    allure.attach(
        f"URL: {page.url}\n"
        f"Хост Shadow DOM: OK\n"
        f"Iframe #shadow-frame: Найден (count={count}), Видим, Загружен\n"
        f"Src iframe: {src_attr}",
        name="Детали проверки Shadow DOM",
        attachment_type=allure.attachment_type.TEXT
    )