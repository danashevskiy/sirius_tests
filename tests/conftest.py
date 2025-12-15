import pytest
from playwright.sync_api import Page, sync_playwright
from pages.sirius_test_registration import SiriusRegistrationPage


@pytest.fixture(scope='function')
def chromium_page() -> Page:
    with sync_playwright() as playwright:
        chromium = playwright.chromium.launch(headless=False)
        page = chromium.new_page()
        yield page
        #page.pause()

@pytest.fixture(scope='function')
def sirius_test_reg(chromium_page: Page) -> SiriusRegistrationPage:
    return SiriusRegistrationPage(chromium_page)

