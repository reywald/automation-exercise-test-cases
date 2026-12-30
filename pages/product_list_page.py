from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class ProductListPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self._special_offer_image = page.get_by_role(
            "img", name="Website for practice")
        self._search_input = page.get_by_placeholder("Search Product")
        self._search_button = page.locator("#submit_search")
        self._heading = page.get_by_role(
            "heading", level=2, name="ALL PRODUCTS")
        self._category_heading = page.get_by_role(
            "heading", level=2, name="CATEGORY")
        self._brands_heading = page.get_by_role(
            "heading", level=2, name="BRANDS")
        self._product_list = page.locator(
            ".features_items .product-image-wrapper")
        self._product_item = ".productinfo"

    def view_product_by_index(self, index=0):
        self._product_list.nth(
            index=index - 1).locator(f"a[href^='/product_details/']").click()

    def view_product_by_name(self, text=""):
        self._product_list.filter(has_text=text).locator(
            f"a[href*='product_details']").click()

    def add_product_to_cart_by_index(self, index=0):
        self._product_list.nth(index - 1).hover()
        self._product_list.nth(
            index - 1).locator(".product-overlay .add-to-cart").click()

    def add_product_to_cart_by_name(self, text=""):
        self._product_list.filter(has_text=text).hover()
        self._product_list.filter(has_text=text).locator(
            f"a[href*='product_details']"
        ).click()

    def get_selected_product_by_index(self, index):
        """
        Get info about a selected product
        """
        return {
            "name": self._product_list.nth(index - 1).locator(f"{self._product_item} > p").inner_text(),
            "price": self._product_list.nth(index - 1).locator(f"{self._product_item} > h2").inner_text(),
            "quantity": "1"
        }

    def get_products_count(self):
        """
        Get the count of products on the product list page
        """
        return self._product_list.count()

    def search_product(self, product_text=""):
        self._search_input.fill(product_text)
        self._search_button.click()

    def verify_page(self):
        self.check_and_close_modal()
        self.check_and_close_ad()
        expect(self.page).to_have_url("products")
        expect(self._special_offer_image).to_be_visible()
        expect(self._heading).to_be_visible()
        expect(self._category_heading).to_be_visible()
        expect(self._product_list).to_have_count(34)
