from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.__home_button = page.get_by_role("link", name="Home")
        self.__products_button = page.get_by_role("link", name="Products")
        self.__cart_button = page.get_by_role("link", name="Cart")
        self.__signup_login_button = page.get_by_role(
            "link", name="Signup / Login")
        self.__logout_button = page.get_by_role("link", name="Logout")
        self.__delete_button = page.get_by_role("link", name="Delete Account")

    def access_home(self):
        self.page.goto("")

    def access_products(self):
        self.__products_button.click()

    def access_signup_login(self):
        self.__signup_login_button.click()

    def access_cart(self):
        self.__cart_button.click()

    def delete_account(self):
        self.__delete_button.click()

    def logout(self):
        self.__logout_button.click()

    def loggedin_user(self, username=""):
        return self.page.get_by_text(f"Logged in as {username}")

    def verify_page(self):
        raise NotImplementedError(
            "This function must be implemented in all pages.")
