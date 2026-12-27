from playwright.sync_api import expect, Page
from typing import Dict

from .product_list_page import ProductListPage


class ProductCategoryPage(ProductListPage):
    """
    Encapsulates the category product page displayed when a user 
    clicks a category menu item.
    """

    def __init__(self, page: Page, selected_menu: Dict[str, str]) -> None:
        super().__init__(page)
        self.__selected_menu = selected_menu

        # Web elements
        self._heading = page.get_by_role(
            "heading", level=2,
            name=f"{selected_menu.get("category", "").title()} - {selected_menu.get("sub_category")} Products")
        self.__bread_crumb = page.get_by_text(
            f"{selected_menu.get("category", "").title()} > {selected_menu.get("sub_category")}")

    def verify_page(self):
        expect(self.page).to_have_url(self.__selected_menu.get("url", ""))
        expect(self._heading).to_be_visible()
        expect(self.__bread_crumb).to_be_visible()
        expect(self._category_heading).to_be_visible()
        expect(self._brands_heading).to_be_visible()
        expect(self._product_list).not_to_have_count(0)
