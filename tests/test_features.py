from playwright.sync_api import expect, Page

from pages.home_page import HomePage
from pages.contact_us_page import ContactUsPage
from pages.test_cases_page import TestCasesPage


def test_contact_us_form(page: Page, test_contact):
    """
    Contact Us Form
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()
    homepage.access_contact_us()

    contactpage = ContactUsPage(page)
    contactpage.verify_page()

    contactpage.fill_contact_form(test_contact)
    contactpage.verify_submission()
    contactpage.navigate_home()
    homepage.verify_page()


def test_test_cases_page(page: Page):
    """
    Verify Test Cases Page
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()
    homepage.access_test_cases()

    testcasepage = TestCasesPage(page)
    testcasepage.verify_page()
