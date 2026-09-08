from playwright.sync_api import Page, expect

from .base_page import BasePage


class SignupLoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Login form
        self.__login_heading = page.get_by_role(
            "heading", name="Login to your account")
        self.__input_email_login = page.locator("form").filter(
            has_text="Login").get_by_placeholder("Email Address")
        self.__input_password_login = page.get_by_role(
            "textbox", name="Password")
        self.__login_button = page.get_by_role("button", name="Login")
        self.__login_error = page.get_by_text(
            "Your email or password is incorrect!")
        self.__register_error = page.get_by_text(
            "Email Address already exist!")

        # Signup form
        self.__register_heading = page.get_by_role(
            "heading", name="New User Signup!")
        self.__input_name_register = page.get_by_role("textbox", name="name")
        self.__input_email_register = page.locator("form").filter(
            has_text="Signup").get_by_role("textbox", name="Email Address")
        self.__register_button = page.get_by_role("button", name="Signup")

    def login_user(self, email="", password=""):
        """
        Fill the Login to your account form
        """
        self.__input_email_login.fill(email)
        self.__input_password_login.fill(password)
        self.__login_button.click()

    def register_new_user(self, name="", email=""):
        """
        Fill the New User Signup! form
        """
        self.__input_name_register.fill(name)
        self.__input_email_register.fill(email)
        self.__register_button.click()

    def verify_page(self):
        expect(self.page).to_have_url("/login")
        expect(self.__login_heading).to_be_visible()
        expect(self.__register_heading).to_be_visible()

    def verify_login_error(self):
        expect(self.__login_error).to_be_visible()

    def verify_register_error(self):
        expect(self.__register_error).to_be_visible()
