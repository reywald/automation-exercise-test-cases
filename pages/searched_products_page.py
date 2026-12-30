from playwright.sync_api import expect, Page
import re

from pages.product_list_page import ProductListPage


class SearchedProductsPage(ProductListPage):

    def __init__(self, page: Page, search_text: str) -> None:
        super().__init__(page)
        self.__search_text = search_text

        # Web elements
        self._special_offer_image = page.get_by_role(
            "img", name="Website for practice")
        self._heading = page.get_by_role(
            "heading", level=2, name="SEARCHED PRODUCTS")

    def get_searched_products_details(self):
        """
        Get info about the search result
        """
        return [{
            "name": product.locator(f"{self._product_item} > p").inner_text(),
            "price": product.locator(f"{self._product_item} > h2").inner_text(),
            "quantity": "1"
        } for product in self._product_list.all()]

    def verify_search_result(self, count=0, ignore=False):
        """
        Verify all the products related to the search are visible
        """
        expect(self._product_list).to_have_count(count)
        for idx in range(count):
            expect(self._product_list.nth(idx)).to_be_visible()
            expect(self._product_list.nth(idx)).to_contain_text(
                self.__search_text, ignore_case=ignore)

    def verify_page(self):
        expect(self.page).to_have_url(re.compile(".*products\\?search=.*"))
        expect(self._special_offer_image).to_be_visible()
        expect(self._heading).to_be_visible()
        expect(self._category_heading).to_be_visible()
