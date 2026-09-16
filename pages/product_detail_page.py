from playwright.sync_api import expect, Page
import re

from pages.base_page import BasePage


class ProductDetailPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__product_image = page.get_by_role(
            "img", name="ecommerce website products").nth(0)
        self.__product_name = page.locator(".product-information > h2")
        self.__product_category = page.locator(
            ".product-information > p").filter(has_text="Category")
        self.__product_price = page.locator(
            ".product-information > span > span")
        self.__product_availability = page.locator(
            ".product-information > p").filter(has_text="Availability")
        self.__product_condition = page.locator(
            ".product-information > p").filter(has_text="Condition")
        self.__product_brand = page.locator(
            ".product-information > p").filter(has_text="Brand")
        self.__product_quantity_input = page.locator("#quantity")
        self.__add_to_cart_button = page.get_by_role(
            "button", name="Add to cart")

    def add_to_cart(self):
        self.__add_to_cart_button.click()

    def change_quantity(self, quantity=0):
        self.__product_quantity_input.fill(str(quantity))

    def get_product_detail(self):
        """
        Get info about the viewed product
        """
        category = self.__product_category.text_content()
        return {
            "name": self.__product_name.inner_text(),
            "category": category.split(": ")[-1] if category else "",
            "price": self.__product_price.inner_text(),
            "quantity": self.__product_quantity_input.input_value()
        }

    def verify_page(self):
        expect(self.page).to_have_url(re.compile(".*product_details/\\d"))
        expect(self.__product_image).to_be_visible()
        expect(self.__product_name).to_be_visible()
        expect(self.__product_category).to_be_visible()
        expect(self.__product_price).to_be_visible()
        expect(self.__product_availability).to_be_visible()
        expect(self.__product_condition).to_be_visible()
        expect(self.__product_brand).to_be_visible()
