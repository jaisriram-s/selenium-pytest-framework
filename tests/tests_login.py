from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage

def test_valid_login(browser):

       browser.get("https://the-internet.herokuapp.com/login")

       login = LoginPage(browser)

       login.enter_username("tomsmith")
       login.enter_password("SuperSecretPassword!")
       login.click_login()
 
       wait = WebDriverWait(browser, 10)

       message = wait.until(
           EC.visibility_of_element_located((By.ID,"flash"))
       ).text

       assert "You logged into a secure area!" in message

def test_invalid_username(browser):

    browser.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(browser)

    login.enter_username("wronguser")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    wait = WebDriverWait(browser, 10)

    message = wait.until(
        EC.visibility_of_element_located((By.ID,"flash"))
    ).text

    assert "Your username is invalid!" in message

def test_invalid_password(browser):

    browser.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(browser)

    login.enter_username("tomsmith")
    login.enter_password("Wrongpassword")
    login.click_login()

    wait = WebDriverWait(browser, 10)

    message = wait.until(
        EC.visibility_of_element_located((By.ID,"flash"))
    ).text

    assert "Your password is invalid!" in message