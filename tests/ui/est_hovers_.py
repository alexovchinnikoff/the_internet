# tests/ui/test_hovers_page_open.py
# tests/ui/test_hovers_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.hovers_page import HoversPageElms, HoversPage

@allure.feature("Hovers")
@allure.story("Проверка всплывающих подписей при наведении")
@allure.title("Тест: Открытие страницы Hovers и проверка функционала всплывающих подписей")
def test_hover_over_avatars(page: Page):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Hovers через меню ---
    with allure.step("2. Переход на страницу Hovers через меню"):
        user.click_element(MainPageElms.LINK_HOVERS)
        user.wait_sec(2)  # Даём время на переход

    # --- Шаг 3: Инициализация локаторов элементов страницы Hovers ---
    with allure.step("3. Локализация элементов на странице Hovers"):
        elms = HoversPageElms()

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert HoversPage.url in page.url, f"Ожидался URL: {HoversPage.url}, но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)

        header_locator.wait_for(state="visible", timeout=3000)
        description_locator.wait_for(state="visible", timeout=3000)

        assert header_locator.is_visible(), "Заголовок 'Hovers' не виден"
        assert description_locator.is_visible(), "Описание функциональности не видно"

        header_text = header_locator.inner_text()
        description_text = description_locator.inner_text()

        print(f"✅ Заголовок: {header_text}")
        print(f"✅ Описание: {description_text}")

    # --- Шаг 6: Проверка количества аватаров ---
    with allure.step("6. Проверка количества контейнеров с аватарами"):
        avatars = page.locator(elms.FIGURE_CONTAINERS)
        avatar_count = avatars.count()
        assert avatar_count == 3, f"Ожидалось 3 аватара, но найдено {avatar_count}"
        print(f"✅ Количество аватаров: {avatar_count}")

    # --- Шаг 7: Проверка появления подписи при наведении (на первом аватаре) ---
    with allure.step("7. Проверка появления подписи при наведении на аватар"):
        first_avatar = avatars.first
        caption = page.locator(elms.FIGCAPTION).first

        # Изначально подпись скрыта
        assert not caption.is_visible(), "Подпись должна быть скрыта до наведения"
        print("✅ Подпись изначально скрыта — корректно")

        # Наводим курсор на аватар
        first_avatar.hover()

        # Ждём появления подписи
        caption.wait_for(state="visible", timeout=3000)

        # Проверяем, что подпись появилась
        assert caption.is_visible(), "Подпись не появилась при наведении"
        print("✅ Подпись появилась после наведения — корректно")

    # --- Шаг 8: Проверка содержимого подписи ---
    with allure.step("8. Проверка содержимого всплывающей подписи"):
        user_name_locator = page.locator(elms.USER_NAME)
        profile_link_locator = page.locator(elms.PROFILE_LINK)

        user_name = user_name_locator.inner_text()
        assert user_name == "name: user1", f"Ожидалось 'name: user1', но получено: {user_name}"
        print(f"✅ Имя пользователя в подписи: {user_name}")

        assert profile_link_locator.is_visible(), "Ссылка 'View profile' не видна"
        profile_link_text = profile_link_locator.inner_text()
        assert "View profile" in profile_link_text, f"Текст ссылки некорректен: {profile_link_text}"
        print(f"✅ Текст ссылки: {profile_link_text}")

    # --- Шаг 9: Создание скриншота ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = "./screenshots/hovers_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Hovers Page Screenshot",
            attachment_type=allure.attachment_type.PNG
        )
        print(f"✅ Скриншот сохранён: {screenshot_path}")

    # --- Шаг 10: Формирование отчёта ---
    with allure.step("10. Формирование отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Описание: {description_text}\n"
            f"Количество аватаров: {avatar_count}\n"
            f"Имя пользователя в подписи: {user_name}\n"
            f"Ссылка 'View profile' видна: {profile_link_locator.is_visible()}\n"
            f"Текст ссылки: {profile_link_text}\n"
            f"Статус теста: УСПЕХ",
            name="Детали проверки всплывающих подписей",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    if not os.environ.get('CI'):
        print("\n" + "=" * 60)
        print("✅ Тест Hovers пройден успешно")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_text}")
        print(f"📝 Описание: {description_text}")
        print(f"👤 Количество аватаров: {avatar_count}")
        print(f"👤 Имя пользователя: {user_name}")
        print(f"🔗 Ссылка 'View profile': {profile_link_text}")
        print(f"📸 Скриншот: {screenshot_path}")
        print("=" * 60 + "\n")