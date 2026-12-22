from playwright.sync_api import expect, Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

        # Navigation menus
        self.__home_button = page.get_by_role("link", name="Home")
        self.__products_button = page.get_by_role("link", name="Products")
        self.__cart_button = page.get_by_role("link", name=" Cart")
        self.__signup_login_button = page.get_by_role(
            "link", name="Signup / Login")
        self.__logout_button = page.get_by_role("link", name="Logout")
        self.__delete_button = page.get_by_role("link", name="Delete Account")
        self.__contact_us_button = page.get_by_role("link", name="Contact us")
        self.__test_cases_button = page.get_by_role(
            "link", name="Test Cases").first

        # Subscription elements
        self.__subscription_header = page.get_by_text("SUBSCRIPTION")
        self.__subscribe_input = page.get_by_role(
            "textbox", name="Your email address")
        self.__subscribe_button = page.locator("#subscribe")
        self.__subscribe_message = page.get_by_text(
            "You have been successfully subscribed!")

    def access_home(self):
        self.page.goto("")

    def access_products(self):
        self.__products_button.click()

    def access_signup_login(self):
        self.__signup_login_button.click()

    def access_test_cases(self):
        self.__test_cases_button.click()

    def access_cart(self):
        self.__cart_button.click()

    def access_contact_us(self):
        self.__contact_us_button.click()

    def delete_account(self):
        self.__delete_button.click()

    def logout(self):
        self.__logout_button.click()

    def loggedin_user(self, username=""):
        return self.page.get_by_text(f"Logged in as {username}")

    def subscribe(self, email=""):
        self.__subscription_header.scroll_into_view_if_needed()
        self.__subscribe_input.fill(email)
        self.__subscribe_button.click()
        expect(self.__subscribe_message).to_be_visible()

    def verify_subscribe_form(self):
        expect(self.__subscription_header).to_be_visible()
        expect(self.__subscribe_input).to_be_visible()
        expect(self.__subscribe_button).to_be_visible()

    def verify_page(self):
        raise NotImplementedError(
            "This function must be implemented in all pages.")
