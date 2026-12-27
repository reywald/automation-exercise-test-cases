from playwright.sync_api import expect, Page, Locator
from typing import Dict, List

from pages.base_page import BasePage


class BrandMenu(BasePage):
    """
    Encapsulates the BRAND menu and menu-items on the home page.
    """

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__brand_heading = page.locator(".left-sidebar").get_by_role(
            "heading", level=2, name="BRANDS")
        self.__brand_options = page.locator(".brands-name a")
        self.__active_menu: Locator
        self.__brand_selected: Dict[str, str]

    def click_brand(self, brand: Dict[str, str]):
        """
        Click a brand
        """
        self.__brand_selected = brand
        self.__active_menu = self.__brand_options.get_by_text(
            brand.get("brand", ""))
        self.__active_menu.click()
        # self.check_and_close_modal()
        # self.check_and_close_ad()

    def get_brands(self) -> List[Dict[str, str]]:
        """
        Fetch all brands in the menu
        """
        return [{"brand": brand.inner_text().split("\n")[-1].title(),
                 "quantity": brand.inner_text().split("\n")[0].strip("()"),
                 "url": brand.get_attribute("href") or ""}
                for brand in self.__brand_options.all()
                if brand.inner_text()]

    def get_selected_brand(self) -> Dict[str, str]:
        """
        Return the selected brand
        """
        return self.__brand_selected

    def verify_page(self):
        expect(self.__brand_heading).to_be_visible()
        for brand in self.__brand_options.all():
            expect(brand).to_be_visible()
