import allure
from selene import browser, by, be

REPOSITORY = "eroshenkoam/allure-example"
TARGET_FOLDER = "src"


@allure.step("Открываем главную страницу GitHub")
def open_main_page():
    browser.open("https://github.com")


@allure.step("Ищем репозиторий {repo}")
def search_for_repository(repo):
    browser.element(".header-search-button").click()
    browser.element("#query-builder-test").send_keys(repo).submit()


@allure.step("Переходим в репозиторий {repo}")
def go_to_repository(repo):
    browser.element(by.link_text(repo)).click()


@allure.step("Проверяем наличие папки {folder_name}")
def should_see_src_folder(folder_name):
    browser.element(by.link_text(folder_name)).should(be.visible)


def test_github_src_decorator_steps():
    open_main_page()
    search_for_repository(REPOSITORY)
    go_to_repository(REPOSITORY)
    should_see_src_folder(TARGET_FOLDER)