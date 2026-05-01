from __future__ import annotations

import pytest

from pages.signup_page import SignupPage
import time

@pytest.mark.smoke
def test_signup_page_loads_with_expected_controls(driver):
    signup_page = SignupPage(driver)

    signup_page.load()
    signup_page.wait_until_loaded()

    assert signup_page.is_displayed(SignupPage.SIGN_IN_BUTTON)
    assert signup_page.is_displayed(SignupPage.GOOGLE_BUTTON)
    assert signup_page.is_displayed(SignupPage.APPLE_BUTTON)
    assert not signup_page.is_create_account_enabled()


@pytest.mark.regression
def test_create_account_button_enables_after_entering_required_data(driver):
    signup_page = SignupPage(driver)

    signup_page.load()
    signup_page.wait_until_loaded()
    signup_page.fill_signup_form(
        first_name="Test",
        last_name="Engineer",
        email="qa.automation@example.com",
        password="Password@123",
        confirm_password="Password@123",
    )
    signup_page.accept_terms()

    assert signup_page.is_create_account_enabled()


@pytest.mark.regression
def test_password_toggle_changes_password_field_type(driver):
    signup_page = SignupPage(driver)

    signup_page.load()
    signup_page.wait_until_loaded()
    assert signup_page.password_input_type() == "password"

    signup_page.click_password_toggle()

    assert signup_page.password_input_type() == "text"


@pytest.mark.regression
def test_confirm_password_toggle_changes_field_type(driver):
    signup_page = SignupPage(driver)

    signup_page.load()
    signup_page.wait_until_loaded()
    assert signup_page.confirm_password_input_type() == "password"

    signup_page.click_confirm_password_toggle()

    assert signup_page.confirm_password_input_type() == "text"

    time.sleep(20)
