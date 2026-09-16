from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class AddedToCartModal(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__added_heading = page.locator("#cartModal").get_by_role(
            "heading", level=4, name="Added!")
        self.__added_text = page.locator("#cartModal").get_by_text(
            "Your product has been added to cart.")
        self.__continue_button = page.locator("#cartModal").get_by_role(
            "button", name="Continue Shopping")
        self.__view_cart_link = page.locator("#cartModal").get_by_role(
            "link", name="View Cart")

    def continue_shopping(self):
        self.__continue_button.click()

    def view_cart(self):
        self.__view_cart_link.click()

    def verify_page(self):
        expect(self.__added_heading).to_be_visible()
        expect(self.__added_text).to_be_visible()
        expect(self.__view_cart_link).to_be_visible()
        expect(self.__continue_button).to_be_visible()
