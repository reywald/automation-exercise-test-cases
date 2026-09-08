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
        self.__product_list = page.locator(".product-image-wrapper")

    def view_product_by_index(self, index=0):
        self.__product_list.nth(
            index=index - 1).locator(f"a[href='/product_details/{index}']").click()

    def view_product_by_name(self, text=""):
        self.__product_list.filter(has_text=text).locator(
            f"a[href*='product_details']").click()

    def search_product(self, product_text=""):
        self.__search_input.fill(product_text)
        self.__search_button.click()

    def verify_page(self):
        expect(self.page).to_have_url("products")
        expect(self.__special_offer_image).to_be_visible()
        expect(self.__all_products_heading).to_be_visible()
        expect(self.__category_heading).to_be_visible()
        expect(self.__product_list).to_have_count(34)
