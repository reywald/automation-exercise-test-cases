from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class TestCasesPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__heading = page.get_by_role(
            "heading", level=2, name="TEST CASES")
        self.__test_case_link = page.locator(
            ".panel-title > a[href*='#collapse']")

    def verify_page(self):
        expect(self.page).to_have_url("test_cases")
        expect(self.__heading).to_be_visible()
        expect(self.__test_case_link).to_have_count(26)
