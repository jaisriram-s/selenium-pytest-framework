import pytest
from selenium import webdriver


@pytest.fixture
def selenium_driver():

    print("\n1. Opening Chrome")

    driver = webdriver.Chrome()

    yield driver

    print("\n4. Closing Chrome")

    driver.quit()


@pytest.fixture
def open_application(selenium_driver):

    print("\n2. Opening Application")

    selenium_driver.get("https://the-internet.herokuapp.com/login")

    yield selenium_driver

    print("\n3, Application fixture completed")