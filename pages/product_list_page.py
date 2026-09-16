from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class ProductListPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__special_offer_image = page.get_by_role(
            "img", name="Website for practice")
        self.__search_input = page.get_by_placeholder("Search Product")
        self.__search_button = page.locator("#submit_search")
        self.__all_products_heading = page.get_by_role(
            "heading", level=2, name="ALL PRODUCTS")
        self.__category_heading = page.get_by_role(
            "heading", level=2, name="CATEGORY")
        self.__product_list = page.locator(
            ".features_items .product-image-wrapper")
        self.__product_item = ".productinfo"

    def view_product_by_index(self, index=0):
        self.__product_list.nth(
            index=index - 1).locator(f"a[href^='/product_details/']").click()

    def view_product_by_name(self, text=""):
        self.__product_list.filter(has_text=text).locator(
            f"a[href*='product_details']").click()

    def add_product_to_cart_by_index(self, index=0):
        self.__product_list.nth(index - 1).hover()
        self.__product_list.nth(
            index - 1).locator(".product-overlay .add-to-cart").click()

    def check_and_close_modal(self):
        """
        Check if a modal dialog overlays the product list page
        """
        if self.page.locator("iframe[name^='aswift_']").nth(1).content_frame.locator(
                "#ad_position_box").is_visible():
            self.page.locator("iframe[name^='aswift_']").nth(1).content_frame.get_by_role(
                "button", name="Close ad").click()

    def check_and_close_ad(self):
        """
        Check if an ad iframe overlays the bottom of a product
        """
        if self.page.locator("iframe[name^='aswift_']").nth(1).content_frame.locator(
            "iframe[name='ad_iframe']").content_frame.get_by_role(
                "link", name="Click Here").is_visible():
            self.page.locator(".grippy-host").click()

    def get_selected_product(self, index):
        """
        Get info about a selected product
        """
        return {
            "name": self.__product_list.nth(index - 1).locator(f"{self.__product_item} > p").inner_text(),
            "price": self.__product_list.nth(index - 1).locator(f"{self.__product_item} > h2").inner_text(),
            "quantity": "1"
        }

    def get_products_count(self):
        """
        Get the count of products on the product list page
        """
        return self.__product_list.count()

    def search_product(self, product_text=""):
        self.__search_input.fill(product_text)
        self.__search_button.click()

    def verify_page(self):
        expect(self.page).to_have_url("products")
        expect(self.__special_offer_image).to_be_visible()
        expect(self.__all_products_heading).to_be_visible()
        expect(self.__category_heading).to_be_visible()
        expect(self.__product_list).to_have_count(34)
