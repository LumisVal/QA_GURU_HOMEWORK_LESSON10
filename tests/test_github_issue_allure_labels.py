import allure
from allure_commons.types import Severity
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


@allure.tag("web", "github", "src")
@allure.severity(Severity.CRITICAL)
@allure.label("owner", "leonid")
@allure.feature("Repository content")
@allure.story("Проверка наличия папки src в репозитории")
@allure.suite("GitHub tests")
@allure.sub_suite("Repository content tests")
@allure.link("https://github.com/eroshenkoam/allure-example", name="Repository")
def test_github_src_allure_labels():
    open_main_page()
    search_for_repository(REPOSITORY)
    go_to_repository(REPOSITORY)
    should_see_src_folder(TARGET_FOLDER)