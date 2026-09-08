from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class CartPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__page_crumb = page.get_by_text("Shopping Cart")

    def verify_page(self):
        expect(self.page).to_have_url("view_cart")
        expect(self.__page_crumb).to_be_visible()
