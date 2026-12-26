from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


@pytest.fixture(scope="function")
def driver():
    browser = webdriver.Firefox()
    yield browser
    browser.quit()
