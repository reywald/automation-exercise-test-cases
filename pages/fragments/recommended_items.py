from playwright.sync_api import expect, Page
from random import choice

from pages.product_list_page import ProductListPage


class RecommendedItems(ProductListPage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__recommended_section = page.locator(".recommended_items")
        self._header = self.__recommended_section.get_by_role(
            "heading", level=2, name="Recommended Items")
        self.__carousel = self.__recommended_section.locator(
            "#recommended-item-carousel")
        self._product_list = self.__carousel.locator(
            ".carousel-inner .item.active .product-image-wrapper")

    def add_product_to_cart_by_index(self, index: int = 0):
        selected_item = self._product_list.nth(index - 1)
        selected_item.locator("a.add-to-cart").click()

    def verify_page(self):
        expect(self._header).to_be_visible()
        self._header.scroll_into_view_if_needed()
        expect(self._product_list).to_have_count(3)
