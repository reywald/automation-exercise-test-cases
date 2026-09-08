from playwright.sync_api import expect, Page

from pages.home_page import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.signup_page import SignupPage
from pages.account_created_page import AccountCreatedPage
from pages.account_deleted_page import AccountDeletedPage


def test_create_user_account(page: Page, test_data):
    """
    Test to create a new user account, verify the action is 
    successful, and delete the account
    """
    home_page = HomePage(page)
    home_page.access_home()
    home_page.access_signup_login()
    signup_page = SignupLoginPage(page)
    signup_page.verify_page()
    fullname = f'{test_data.get("firstname", "")} {test_data.get("lastname", "")}'
    signup_page.register_new_user(
        fullname,
        test_data.get("email", ""))

    # Personal Info
    register_page = SignupPage(page)
    register_page.verify_page(
        fullname,
        test_data.get("email", ""))
    register_page.create_account(test_data)

    # Account created
    account_created_page = AccountCreatedPage(page)
    account_created_page.verify_page()
    account_created_page.continue_to_home()
    expect(home_page.loggedin_user(fullname)).to_be_visible()

    # Delete account
    home_page.delete_account()
    account_deleted_page = AccountDeletedPage(page)
    account_deleted_page.verify_page()
    account_deleted_page.continue_to_home()


def test_valid_login(page: Page, test_user):
    """
    Login User with correct email and password
    """
    firstname, lastname, email, _, password, *_ = test_user.values()

    homepage = HomePage(page)
    homepage.access_home()
    homepage.access_signup_login()

    login_page = SignupLoginPage(page)
    login_page.verify_page()
    login_page.login_user(email=email,
                          password=password)
    expect(homepage.loggedin_user(f"{firstname} {lastname}")).to_be_visible()


def test_invalid_login(page: Page, test_user):
    """
    Login User with incorrect email and password
    """
    email = test_user["email"]

    homepage = HomePage(page)
    homepage.access_home()
    homepage.access_signup_login()

    login_page = SignupLoginPage(page)
    login_page.verify_page()
    login_page.login_user(email=email, password="00000000")
    login_page.verify_login_error()


def test_logout_user(page: Page, test_user):
    """
    Logout User
    """
    firstname, lastname, email, _, password, *_ = test_user.values()

    homepage = HomePage(page)
    homepage.access_home()
    homepage.access_signup_login()

    login_page = SignupLoginPage(page)
    login_page.verify_page()
    login_page.login_user(email=email,
                          password=password)
    expect(homepage.loggedin_user(f"{firstname} {lastname}")).to_be_visible()

    homepage.logout()
    login_page.verify_page()


def test_register_with_existing_email(page: Page, test_user):
    """
    Register User with existing email
    """
    firstname, lastname, email, _, password, *_ = test_user.values()

    homepage = HomePage(page)
    homepage.access_home()
    homepage.access_signup_login()

    signup_page = SignupLoginPage(page)
    signup_page.verify_page()
    fullname = f'{test_user.get("firstname", "")} {test_user.get("lastname", "")}'
    signup_page.register_new_user(
        fullname,
        test_user.get("email", ""))
    signup_page.verify_register_error()
    page.pause()
