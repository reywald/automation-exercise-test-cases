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

    def verify_page(self):
        expect(self.page).to_have_url(re.compile(".*product_details/\\d"))
        expect(self.__product_image).to_be_visible()
        expect(self.__product_name).to_be_visible()
        expect(self.__product_category).to_be_visible()
        expect(self.__product_price).to_be_visible()
        expect(self.__product_availability).to_be_visible()
        expect(self.__product_condition).to_be_visible()
        expect(self.__product_brand).to_be_visible()
