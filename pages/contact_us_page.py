from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class ContactUsPage(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__contact_us_heading = page.get_by_role(
            "heading", level=2, name="CONTACT US")
        self.__form_heading = page.get_by_role(
            "heading", level=2, name="GET IN TOUCH")
        self.__feedback_heading = page.get_by_role(
            "heading", level=2, name="FEEDBACK FOR US")

        self.__name_input = page.locator(
            "#contact-us-form").get_by_role("textbox", name="Name")
        self.__email_input = page.locator(
            "#contact-us-form").get_by_role("textbox", name="Email")
        self.__subject_input = page.locator(
            "#contact-us-form").get_by_role("textbox", name="Subject")
        self.__message_input = page.locator(
            "#contact-us-form").get_by_role("textbox", name="Your Message Here")
        self.__file_input = page.locator(
            "#contact-us-form").get_by_role("button", name="Choose File")
        self.__submit_button = page.get_by_role("button", name="Submit")

        self.__success_message = page.locator(".contact-form").get_by_text(
            "Success! Your details have been submitted successfully.")
        self.__home_button = page.locator(
            ".contact-form").get_by_role("link", name="Home")

    def fill_contact_form(self, contact_data):
        self.__name_input.press_sequentially(
            contact_data["fullname"], delay=20)
        self.__email_input.press_sequentially(contact_data["email"], delay=20)
        self.__subject_input.press_sequentially(
            contact_data["subject"], delay=20)
        self.__message_input.fill(contact_data["message"])
        self.__file_input.set_input_files(contact_data["file_path"])

        # Register a confirm handler before clicking the submit button
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.__submit_button.click()

    def navigate_home(self):
        self.__home_button.click()

    def verify_submission(self):
        expect(self.__success_message).to_be_visible()
        expect(self.__home_button).to_be_visible()

    def verify_page(self):
        expect(self.page).to_have_url("contact_us")
        expect(self.__contact_us_heading).to_be_visible()
        expect(self.__form_heading).to_be_visible()
        expect(self.__feedback_heading).to_be_visible()
