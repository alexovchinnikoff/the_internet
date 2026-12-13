# tests/ui/test_digest_auth_page_open.py
import os
import allure
import pytest
from playwright.sync_api import Page
from base.user_client import User
from pages.digest_auth_page import DigestAuthPage, DigestAuthPageElms


@pytest.mark.usefixtures("context")
@pytest.mark.parametrize("context", [{"username": "admin", "password": "admin"}], indirect=True)
@allure.feature("Работа с авторизацией — HTTP Digest Auth")
@allure.story("Проверка доступа к странице с Digest Authentication")
@allure.title("Тест: Успешный доступ к странице Digest Auth с автоматической авторизацией")
@allure.description(
    "Сценарий теста:\n"
    "1. Переход на страницу, защищенную HTTP Digest Auth (авторизация применяется через контекст браузера).\n"
    "2. Проверка корректности URL после перехода.\n"
    "3. Валидация видимости ключевых элементов страницы (заголовок и основной текст).\n"
    "4. Фиксация результата (скриншот и детали страницы).\n\n"
    "Примечание: Таймаут увеличен до 90 000 мс из‑за особенностей сервера Heroku (может просыпаться до 60–70 секунд)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_digest_auth_page_open(page: Page):
    """
    Проверяет открытие страницы Digest Auth:
    - переход на страницу с автоматической авторизацией;
    - проверку корректности URL;
    - видимость ключевых элементов (заголовок, текст);
    - фиксацию результатов и скриншот.
    """
    user = User(page)
    elms = DigestAuthPageElms()
    base_url = DigestAuthPage.url

    # --- Шаг 1: Переход на страницу (авторизация применяется автоматически) ---
    with allure.step("Переход на страницу Digest Auth (авторизация через контекст браузера)"):
        # Увеличенный таймаут (90 000 мс = 90 секунд) необходим,
        # потому что сервер Heroku на бесплатном тарифе засыпает
        # и может просыпаться до 60–70 секунд. Стандартный таймаут (30 с) недостаточен.
        page.goto(base_url, wait_until="domcontentloaded", timeout=90000)
        user.wait_sec(1)

    # --- Шаг 2: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы"):
        page_header = page.locator(elms.PAGE_HEADER)
        page_text = page.locator(elms.PAGE_TEXT)

    # --- Шаг 3: Валидация URL и контента страницы ---
    with allure.step("Проверка корректности URL и видимости элементов"):
        # Проверяем URL
        assert "/digest_auth" in page.url, f"Неверный URL страницы. Ожидался /digest_auth, но получен {page.url}"

        # Проверяем наличие элементов в DOM
        assert page_header.count() > 0, "Заголовок страницы отсутствует в DOM"
        assert page_text.count() > 0, "Текст страницы отсутствует в DOM"

        # Проверяем видимость элементов
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert page_text.is_visible(), "Текст страницы не виден"

    # --- Шаг 4: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базовых элементов"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Текст: {page_text.inner_text()}\n"
            f"Статус: Все базовые элементы присутствуют и видны",
            name="Детали проверки Digest Auth",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 5: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        # Используем относительный путь для переносимости теста (CI/CD, другие машины)
        screenshot_dir = "./screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, "digest_auth_page_open.png")

        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Digest Auth Page Open Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 6: Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница Digest Auth загружена корректно\n"
            "✓ URL соответствует ожидаемому (/digest_auth)\n"
            "✓ Заголовок страницы виден\n"
            "✓ Текст страницы виден\n"
            "⚠️ Примечание: сервер Heroku может просыпаться до 60–70 секунд, поэтому таймаут увеличен до 90 000 мс",
            name="Итог проверки открытия страницы Digest Auth",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    if not os.environ.get('CI'):
        print(f"\n✅ Страница Digest Auth успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {page_header.inner_text()}")
        print(f"📝 Текст: {page_text.inner_text()}")
        print(f"📸 Скриншот сохранён: {screenshot_path}")
        print("✅ Все базовые проверки пройдены")