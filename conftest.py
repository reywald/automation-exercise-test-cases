import pytest
from playwright.sync_api import Playwright, Browser, BrowserContext

from utils.test_data import (
    create_user_details,
    registered_user_details,
    contact_us_data)


@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    browser = playwright.chromium.launch(
        channel="chrome", headless=False, args=["--start-maximized"])
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser):
    context = browser.new_context(
        base_url="https://automationexercise.com/",
        no_viewport=True,
        # record_video_dir="videos/",
        # record_video_size={"width": 640, "height": 480}
    )
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext):
    page = context.new_page()
    page.set_default_timeout(10000)
    page.set_default_navigation_timeout(120000)
    yield page
    page.close()


@pytest.fixture(scope="function")
def test_data():
    return create_user_details()


@pytest.fixture(scope="session")
def test_user():
    return registered_user_details()


@pytest.fixture(scope="function")
def test_contact():
    return contact_us_data()
