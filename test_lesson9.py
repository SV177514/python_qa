# test_lesson9.py
from playwright.sync_api import expect

def test_open_page(page):
    # Крок 1 — відкриваємо сторінку
    page.goto("https://playwright.dev")

    # Крок 2 — перевіряємо заголовок сторінки
    assert "Playwright" in page.title()

def test_check_heading(page):
    page.goto("https://playwright.dev")

    # Знаходимо заголовок h1 і перевіряємо його текст
    heading = page.locator("h1")
    expect(heading).to_be_visible()           # елемент видимий
    expect(heading).to_contain_text("Playwright")  # містить текст

def test_get_started_button(page):
    page.goto("https://playwright.dev")
    link = page.get_by_role("link", name="Get started")
    expect(link).to_be_visible()
    link.click() 
    expect(page).to_have_url("https://playwright.dev/docs/intro")

def test_search_docs(page):
    page.goto("https://playwright.dev")
    button = page.get_by_role("button", name="Search")
    expect(button).to_be_visible()
    button.click()
    search = page.get_by_placeholder("Search")
    search.fill("locators")
    search.press("Enter")
    expect(page).to_have_url("https://playwright.dev/docs/locators")