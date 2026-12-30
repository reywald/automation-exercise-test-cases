from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class CartPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__page_crumb = page.get_by_text("Shopping Cart", exact=True).first
        self.__checkout_button = page.get_by_text("Proceed To Checkout")
        self.__cart_table = page.locator("#cart_info_table")
        self.__cart_item = self.__cart_table.locator("tbody > tr")
        self.__cart_item_image = "td.cart_product a img"
        self.__cart_item_description = "td.cart_description"
        self.__cart_item_price = "td.cart_price"
        self.__cart_item_quantity = "td.cart_quantity button"
        self.__cart_item_total = "td.cart_total"
        self.__cart_item_delete = "td.cart_delete a"
        self.__empty_cart_message = page.locator("#empty_cart p")

    def verify_cart_items(self, selected_products):
        """
        Verify that the cart items match the selected products

        Structure:
            cart_description = {product_name} {category}
            price = {product_price}
            quantity = {product_quantity}
            total = {product_price} * {product_quantity}
        """
        for idx, item in enumerate(selected_products):
            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_image)).to_be_visible()
            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_description)).to_contain_text(item["name"])

            if "category" in item:
                expect(self.__cart_item.nth(idx).locator(
                    self.__cart_item_description)).to_contain_text(item["category"])

            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_price)).to_have_text(item["price"])
            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_quantity)).to_have_text(item["quantity"])

            note, __, price = item["price"].partition(" ")
            expected_total = f"{note}{__}{int(price) * int(item["quantity"])}"
            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_total)).to_have_text(expected_total)
            expect(self.__cart_item.nth(idx).locator(
                self.__cart_item_delete)).to_be_visible()

    def delete_item(self, product_name: str):
        """
        Delete an item in the cart given its product name
        """
        target_product = self.__cart_item.filter(has_text=product_name)
        expect(target_product).to_be_visible()
        target_product.locator(self.__cart_item_delete).click()
        expect(target_product).not_to_be_visible()

    def empty_cart(self):
        """
        Delete all items in the cart
        """
        for product_item in self.__cart_item.all():
            product_item.locator(self.__cart_item_delete).click()

        expect(self.__cart_table).not_to_be_visible()
        expect(self.__empty_cart_message).to_contain_text("Cart is empty!")

    def verify_page(self):
        expect(self.page).to_have_url("view_cart")
        expect(self.__page_crumb).to_be_visible()
        if self.__cart_table.is_visible():
            expect(self.__checkout_button).to_be_visible()
            expect(self.__cart_table.locator("tr")).not_to_have_count(0)
