from playwright.sync_api import expect, Page
from typing import Dict

from .product_list_page import ProductListPage


class ProductBrandPage(ProductListPage):
    """
    Encapsulates the product brand page displayed when a user 
    clicks a brand menu item.
    """

    def __init__(self, page: Page, selected_brand: Dict[str, str]) -> None:
        super().__init__(page)
        self.__selected_brand = selected_brand

        # Web elements
        self._heading = page.get_by_role(
            "heading", level=2,
            name=f"Brand - {selected_brand.get("brand", "").title()} Products")
        self.__bread_crumb = page.locator(".breadcrumb li.active").filter(
            has_text=f"{selected_brand.get("brand", "").title()}")

    def verify_page(self):
        # expect(self.page).to_have_url(self.__selected_brand.get("url", ""))
        expect(self._heading).to_be_visible()
        expect(self.__bread_crumb).to_be_visible()
        expect(self._category_heading).to_be_visible()
        expect(self._brands_heading).to_be_visible()
        expect(self._product_list).to_have_count(
            int(self.__selected_brand.get("quantity", "")))
