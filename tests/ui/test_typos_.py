# tests/ui/test_typos_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.typos_page import TyposPageElms

@allure.feature("Typos")
@allure.story("Проверка случайного появления опечаток")
@allure.title("Тест: Обнаружение опечаток при многократных загрузках страницы")
def test_typos_random_appearance(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_TYPOS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = TyposPageElms()

    # Параметры теста
    TOTAL_LOADS = 10  # Общее количество загрузок для статистики
    TYPED_PATTERNS = [
        "demonstrates a typo being introdused",  # частая опечатка — «introdused» вместо «introduced»
        "demostrates a typo",                   # ещё один возможный вариант
        "demonstartes a typo"                   # альтернативный вариант опечатки
    ]

    typo_count = 0  # счётчик страниц с опечатками
    load_results = []  # список результатов каждой загрузки

    # 1. Цикл многократных загрузок страницы
    for load_num in range(1, TOTAL_LOADS + 1):
        # Переходим на страницу
        page.goto("https://the-internet.herokuapp.com/typos")
        page.wait_for_load_state("networkidle")

        # 2. Проверка заголовка и описания на каждой загрузке
        assert page.locator(elms.PAGE_HEADER).is_visible(), f"Заголовок не виден на загрузке {load_num}"
        assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), f"Описание не видно на загрузке {load_num}"

        # Получаем полный текст описания для анализа
        description_text = page.text_content(elms.PAGE_DESCRIPTION)

        # 3. Проверяем наличие опечаток в текущем описании
        has_typo = any(pattern in description_text for pattern in TYPED_PATTERNS)
        if has_typo:
            typo_count += 1

        # Сохраняем результат этой загрузки
        load_results.append({
            "load_number": load_num,
            "has_typo": has_typo,
            "description_text": description_text
        })

        # Небольшая пауза между загрузками для стабильности
        page.wait_for_timeout(100)

    # 4. Анализ результатов серии загрузок
    typo_percentage = (typo_count / TOTAL_LOADS) * 100

    # Проверяем, что опечатки действительно появляются (хотя бы в 10 % случаев)
    assert typo_percentage >= 10, f"Опечатки появляются слишком редко: {typo_percentage:.1f}% (ожидалось ≥10%)"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 5. Фиксация результата
    allure.attach(
        f"Всего загрузок: {TOTAL_LOADS}\n"
        f"Страниц с опечатками: {typo_count}\n"
        f"Процент появления опечаток: {typo_percentage:.1f}%\n"
        f"Результаты по загрузкам:\n" +
        "\n".join([
            f"  Загрузка {r['load_number']}: {'Опечатка ЕСТЬ' if r['has_typo'] else 'Опечатки НЕТ'}"
            for r in load_results
        ]),
        name="Детали проверки Typos",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/typos_page.png")
    allure.attach.file(
        "./screenshots/typos_page.png",
        name="Typos Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )