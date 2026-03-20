from selene import browser, by, be

REPOSITORY = "eroshenkoam/allure-example"
TARGET_FOLDER = "src"


def test_github_src_clean_selene():
    browser.open("https://github.com")
    browser.element(".header-search-button").click()
    browser.element("#query-builder-test").send_keys(REPOSITORY).submit()
    browser.element(by.link_text(REPOSITORY)).click()
    browser.element(by.link_text(TARGET_FOLDER)).should(be.visible)