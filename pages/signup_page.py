from datetime import date
from playwright.sync_api import Page, expect

from .base_page import BasePage


class SignupPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Personal Info
        self.__heading = page.get_by_role(
            "heading", name="ENTER ACCOUNT INFORMATION")
        self.__check_mr = page.get_by_role("radio", name="Mr.")
        self.__check_mrs = page.get_by_role("radio", name="Mrs.")
        self.__input_name = page.locator("#name")
        self.__input_email = page.get_by_role("textbox", name="Email *")
        self.__input_password = page.get_by_role(
            "textbox", name="Password *")
        self.__select_birthday = page.locator("#days")
        self.__select_birthmonth = page.locator("#months")
        self.__select_birthyear = page.locator("#years")
        self.__check_newsletter = page.get_by_role(
            "checkbox", name="Sign up for our newsletter!")
        self.__check_offers = page.get_by_role(
            "checkbox", name="Receive special offers from our partners!")
        self.__input_firstname = page.get_by_role(
            "textbox", name="First name *")
        self.__input_lastname = page.get_by_role(
            "textbox", name="Last name *")
        self.__input_company = page.locator("#company")
        self.__input_address = page.get_by_role(
            "textbox", name="Address *")
        self.__select_country = page.get_by_role(
            "combobox", name="Country *")
        self.__input_state = page.get_by_role("textbox", name="State *")
        self.__input_city = page.get_by_role("textbox", name="City *")
        self.__input_zipcode = page.locator("#zipcode")
        self.__input_phone = page.get_by_role(
            "textbox", name="Mobile Number *")
        self.__create_account_button = page.get_by_role(
            "button", name="Create Account")

    def create_account(self, user_details: dict):
        """
        Fill the user account details: personal and address
        """
        if user_details["title"] == "Mr.":
            self.__check_mr.check()
        elif user_details["title"] == "Mrs.":
            self.__check_mrs.check()

        self.__input_password.fill(user_details.get("password", ""))

        # Date of birth
        dob: str = user_details.get("birthday", date.today().isoformat())
        byear, bmonth, bday = dob.split("-")
        self.__select_birthday.select_option(bday.lstrip("0"))
        self.__select_birthmonth.select_option(value=bmonth.lstrip("0"))
        self.__select_birthyear.select_option(byear)
        if user_details.get("newsletter", True):
            self.__check_newsletter.check()
        if user_details.get("special_offers", True):
            self.__check_offers.check()

        # Address Info
        self.__input_firstname.fill(user_details.get("firstname", ""))
        self.__input_lastname.fill(user_details.get("lastname", ""))
        self.__input_company.fill(user_details.get("company", ""))
        self.__input_address.fill(user_details.get("address", ""))
        self.__select_country.select_option(user_details.get("country", ""))
        self.__input_state.fill(user_details.get("state", ""))
        self.__input_city.fill(user_details.get("city", ""))
        self.__input_zipcode.fill(user_details.get("zipcode", ""))
        self.__input_phone.fill(user_details.get("mobile_number", ""))
        self.__create_account_button.click()

    def verify_page(self, name="", email=""):
        expect(self.__heading).to_be_visible()
        expect(self.__input_name).to_be_visible()
        expect(self.__input_name).to_have_value(name)
        expect(self.__input_email).to_be_visible()
        expect(self.__input_email).to_have_value(email)
