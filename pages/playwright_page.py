# pages/playwright_page.py

from playwright.sync_api import Page, expect
#                               ↑
#                    імпортуємо тип Page для підказок

class PlaywrightPage:

    def __init__(self, page: Page):
        #                    ↑
        #          підказка що page це об'єкт типу Page
        self.page = page

        # Всі локатори зберігаємо тут — в одному місці!
        self.heading = page.locator("h1")
        self.get_started_link = page.get_by_role("link", name="Get started")
        self.search_button = page.get_by_role("button", name="Search")

    # Методи — дії на сторінці:

    def goto(self):
        self.page.goto("https://playwright.dev")

    def get_title(self):
        return self.page.title()

    def get_heading(self):
        expect(self.heading).to_be_visible() 
    

    def click_get_started(self):
        self.get_started_link.click()

    def search(self,query):
        #              ↑
        #    параметр — що шукати
        self.search_button.click()
        search_input = self.page.get_by_placeholder("Search")
        search_input.fill(query)
        search_input.press("Enter")

    