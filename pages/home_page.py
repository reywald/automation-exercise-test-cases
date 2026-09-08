from playwright.sync_api import expect, Page

from .base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # web elements
        self.__header1 = page.get_by_text("AutomationExercise").nth(0)
        self.__header2 = page.get_by_text(
            "Full-Fledged practice website for Automation Engineers").nth(0)

    def verify_page(self):
        expect(self.__header1).to_be_visible()
        expect(self.__header2).to_be_visible()
