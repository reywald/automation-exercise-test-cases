from playwright.sync_api import Page, expect

from .base_page import BasePage


class AccountCreatedPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # web elements
        self.__heading = self.page.get_by_role(
            "heading", name="ACCOUNT CREATED!")
        self.__continue_button = self.page.get_by_role("link", name="Continue")

    def verify_page(self):
        expect(self.__heading).to_be_visible()

    def continue_to_home(self):
        self.__continue_button.click()
