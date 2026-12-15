from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    
    username = (By.ID, "username")
    password = (By.ID, "password")
    login_button = (By.XPATH, "//button[@type='submit']")
    message = (By.ID,"flash")

    def __init__(self, driver):
         self.driver = driver

    def enter_username(self, username):
        self.enter_text(self.username, username)

    def enter_password(self, password):
        self.enter_text(self.password, password)

    def click_login(self):
        self.click(self.login_button)

    def get_message(self):
        return self.get_text(self.message)

# Updated through Github workflow practice

# Working on login feature branch

# Practicing GitHub Pull Request