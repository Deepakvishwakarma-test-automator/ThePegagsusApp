from __future__ import annotations

import pytest

from pages.signup_page import SignupPage


@pytest.mark.regression
def test_sign_in_button_navigates_away_from_signup(driver):
    signup_page = SignupPage(driver)

    signup_page.load()
    signup_page.wait_until_loaded()
    starting_url = signup_page.current_url()

    signup_page.click_sign_in()

    assert signup_page.current_url() != starting_url
