from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BaseCode:
    def __init__(self,driver,timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,timeout)

    def define_locator(self,locator):
        self.locator = self.wait.until(EC.visibility_of_element_located(locator))
        return self.locator

