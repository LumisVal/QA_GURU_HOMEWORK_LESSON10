import allure
from selene import browser, by, be

REPOSITORY = "eroshenkoam/allure-example"
TARGET_FOLDER = "src"


def test_github_src_lambda_steps():
    with allure.step("Открываем главную страницу GitHub"):
        browser.open("https://github.com")

    with allure.step(f"Ищем репозиторий {REPOSITORY}"):
        browser.element(".header-search-button").click()
        browser.element("#query-builder-test").send_keys(REPOSITORY).submit()

    with allure.step(f"Переходим в репозиторий {REPOSITORY}"):
        browser.element(by.link_text(REPOSITORY)).click()

    with allure.step(f"Проверяем наличие папки {TARGET_FOLDER}"):
        browser.element(by.link_text(TARGET_FOLDER)).should(be.visible)