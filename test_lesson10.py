from playwright.sync_api import expect
from pages.playwright_page import PlaywrightPage


def test_page_title(page):
    # Створюємо об'єкт сторінки:
    pw_page = PlaywrightPage(page)
    #  ↑              ↑
    # наш об'єкт   передаємо браузер

    pw_page.goto()  # відкриваємо сторінку через метод

    assert "Playwright" in pw_page.get_title()


def test_heading_visible(page):
    # Створюємо об'єкт сторінки:
    heading = PlaywrightPage(page)
    heading.goto()
    heading.get_heading()



def test_get_started(page):
    # Створюємо об'єкт сторінки:
    link = PlaywrightPage(page)
    link.goto()
    link.click_get_started()
    expect(page).to_have_url("https://playwright.dev/docs/intro")



def test_search(page):
    # Створюємо об'єкт сторінки:
    search= PlaywrightPage(page)
    search.goto()
    search.search("locators")
    expect(page).to_have_url("https://playwright.dev/docs/locators")

def test_search_fix(page):
    # Створюємо об'єкт сторінки:
    search_fix= PlaywrightPage(page)
    search_fix.goto()
    search_fix.search("fixtures")
    expect(page).to_have_url("https://playwright.dev/docs/test-fixtures")
