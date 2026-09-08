from playwright.sync_api import expect, Page

from pages.home_page import HomePage
from pages.cart_page import CartPage


def test_user_subscription(page: Page, test_user):
    """
    Verify Subscription in home page
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.verify_subscribe_form()
    homepage.subscribe(email=test_user["email"])
    page.pause()


def test_subscription_from_cart(page: Page, test_user):
    """
    Verify Subscription in Cart page
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_cart()
    cartpage = CartPage(page)
    cartpage.verify_page()
    cartpage.verify_subscribe_form()
    cartpage.subscribe(email=test_user["email"])
    page.pause()
