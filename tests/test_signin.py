import pytest

from conftest import driver
from pages.signin_page import SigninPage
from utilities.config_reader import ReadProperties

@pytest.mark.regression
def testSignin(driver):

    signin = SigninPage(driver)

    url = ReadProperties.base_url()
    username = ReadProperties.username()
    password = ReadProperties.password()
    new_url = 'https://web-qa-wkyg.onrender.com/workspace'

    signin.open_url(url)

    signin.enter_username(username)
    signin.enter_password(password)
    signin.submit()

    assert not new_url == signin.current_url()






