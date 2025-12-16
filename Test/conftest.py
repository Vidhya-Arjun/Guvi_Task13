import pytest
from selenium import webdriver


@pytest.fixture(scope='function')
def setup():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
