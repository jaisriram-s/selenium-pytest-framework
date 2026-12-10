import pytest
from pages.login_page import LoginPage


@pytest.fixture(params=[
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("wronguser", "SuperSecretPassword!", "Your username is invalid!"),
    ("tomsmith", "wrongpassword", "Your password is invalid!")
])

def login_data(request):

    return request.param


def test_login_with_fixture(selenium_driver, login_data):

    username, password, expected_message = login_data

    selenium_driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(selenium_driver)

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    message = login.get_message()

    assert expected_message in message




