from playwright.sync_api import expect, Page
import re

from pages.base_page import BasePage


class SearchedProductsPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__special_offer_image = page.get_by_role(
            "img", name="Website for practice")
        self.__all_products_heading = page.get_by_role(
            "heading", level=2, name="SEARCHED PRODUCTS")
        self.__category_heading = page.get_by_role(
            "heading", level=2, name="CATEGORY")
        self.__product_list = page.locator(".product-image-wrapper")

    def verify_search_result(self, count=0, product_text="", ignore=False):
        expect(self.__product_list).to_have_count(count)
        for idx in range(count):
            expect(self.__product_list.nth(idx)).to_be_visible()
            expect(self.__product_list.nth(idx)).to_contain_text(
                product_text, ignore_case=ignore)

    def verify_page(self):
        expect(self.page).to_have_url(re.compile(".*products\\?search=.*"))
        expect(self.__special_offer_image).to_be_visible()
        expect(self.__all_products_heading).to_be_visible()
        expect(self.__category_heading).to_be_visible()
