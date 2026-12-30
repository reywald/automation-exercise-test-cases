from playwright.sync_api import expect, Page
import re

from pages.base_page import BasePage


class ReviewForm(BasePage):

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        # Web elements
        self.__review_section = page.locator(".category-tab.shop-details-tab")
        self.__heading = self.__review_section.get_by_role(
            "link", name="Write Your Review")
        self.__review_form = self.__review_section.locator("form#review-form")
        self.__review_form_name = self.__review_form.get_by_role(
            "textbox", name="Your Name")
        self.__review_form_email = self.__review_form.get_by_role(
            "textbox", name="Email Address")
        self.__review_form_reviews = self.__review_form.get_by_role(
            "textbox", name="Add Review Here!")
        self.__review_form_submit = self.__review_form.get_by_role(
            "button", name="Submit")
        self.__review_success_alert = self.__review_form.locator(
            "#review-section span")

    def fill_review_form(self, name: str, email: str, review: str):
        """
        Fill the review form
        """
        self.__review_form_name.clear()
        self.__review_form_name.fill(name)
        self.__review_form_email.clear()
        self.__review_form_email.fill(email)
        self.__review_form_reviews.clear()
        self.__review_form_reviews.fill(review)
        self.__review_form_submit.click()

    def verify_success(self):
        expect(self.__review_success_alert).to_have_text(
            "Thank you for your review.")

    def verify_page(self):
        expect(self.__review_section).to_be_attached()
        expect(self.__heading).to_be_visible()
        expect(self.__review_form).to_be_attached()
        expect(self.__review_form_name).to_be_visible()
        expect(self.__review_form_email).to_be_visible()
        expect(self.__review_form_reviews).to_be_visible()
        expect(self.__review_form_submit).to_be_visible()
