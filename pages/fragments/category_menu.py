from playwright.sync_api import expect, Page, Locator
from typing import Dict, List

from pages.base_page import BasePage


class CategoryMenu(BasePage):
    """
    Encapsulates the CATEGORY menu and menu-items on the home page.
    """

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__category_heading = page.locator(".left-sidebar").get_by_role(
            "heading", level=2, name="CATEGORY")
        self.__category_options = page.locator("h4.panel-title > a")
        self.__active_menu: Locator
        self.__category_selected: Dict[str, str]

    def click_category(self, category_name: str):
        """
        Click a menu
        """
        self.__active_menu = self.__category_options.get_by_text(
            category_name, exact=True)
        self.__active_menu.click()
        self.check_and_close_modal()
        self.check_and_close_ad()
        print(self.__active_menu.inner_text())

    def click_sub_category(self, sub_category_name: str):
        """
        Click a sub-menu
        """
        sub_category = self.page.locator(
            f"#{self.__active_menu.inner_text().title()}").get_by_role("link", name=sub_category_name)
        print(sub_category.inner_text())
        self.__category_selected = {
            "category": self.__active_menu.inner_text(),
            "sub_category": sub_category_name,
            "url": sub_category.get_attribute("href") or "",
        }
        sub_category.click()

    def get_categories(self) -> List[str]:
        """
        Fetch all categories in the menu
        """
        return [menu.inner_text().title() for menu in self.__category_options.all()
                if menu.inner_text()]

    def get_sub_categories(self, category_name: str) -> List[str]:
        """
        Fetch all sub-categories under the menu
        """
        category_option = self.page.locator(f"#{category_name}")
        expect(category_option).to_be_attached()
        return [menu.inner_text() for menu in category_option.get_by_role("link").all()
                if menu.inner_text()]

    def get_selected_category(self) -> Dict[str, str]:
        """
        Return the selected category
        """
        return self.__category_selected

    def verify_page(self):
        expect(self.__category_heading).to_be_visible()
        for category in self.__category_options.all():
            expect(category).to_be_visible()
            # print(category.inner_text())
