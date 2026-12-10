import pytest
from pages.login_page import LoginPage
from utilities.excel_reader import get_login_data

@pytest.mark.parametrize(
    "username, password, expected_message",
     get_login_data()
)
def test_login(selenium_driver, username, password, expected_message):

    selenium_driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(selenium_driver)

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    message = login.get_message()

    assert expected_message in message