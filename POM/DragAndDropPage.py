import pytest
from selenium import webdriver
from selenium.common import TimeoutException, ElementNotInteractableException, MoveTargetOutOfBoundsException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from POM.BaseCode import BaseCode


class DragAndDropPage(BaseCode):

    URL = "https://jqueryui.com/droppable/"
    FRAME_ID = 0
    SOURCE_ELEMENT_XPATH = (By.ID,"draggable")
    TARGET_ELEMENT_XPATH = (By.ID,"droppable")

    def __init__(self, driver,timeout=10):
        super().__init__(driver,timeout)

    def get_source_location(self):
        source = self.define_locator(self.SOURCE_ELEMENT_XPATH)
        return source.location


    def open_page(self):

        try:
            self.driver.get(self.URL)

            # wait until page is fully loaded
            self.wait.until(
                lambda d: d.execute_script("return document.readyState") == "complete")

            # wait & switch to iframe safely
            self.wait.until(
                EC.frame_to_be_available_and_switch_to_it(self.FRAME_ID))

        except TimeoutException:
            pytest.fail("Timed out waiting for page to load")

    def set_source_and_target(self):



        try:
            source = self.define_locator(self.SOURCE_ELEMENT_XPATH)
            target = self.define_locator(self.TARGET_ELEMENT_XPATH)
            act_chains = ActionChains(self.driver)
            act_chains.drag_and_drop(source,target).perform()

        except ElementNotInteractableException:
            pytest.fail("Element present but not interactable")


    def set_source_target_for_mouseaction(self):

        try:
            source = self.wait.until(EC.presence_of_element_located(self.SOURCE_ELEMENT_XPATH))
            source_location = source.location
            target = self.wait.until(EC.presence_of_element_located(self.TARGET_ELEMENT_XPATH))
            act_chains = ActionChains(self.driver)
            act_chains.click_and_hold(source).move_to_element(target).release().perform()


        except MoveTargetOutOfBoundsException:
            pytest.fail("Target element is outside the viewport")

    def is_source_moved(self,before_location):
        after_location = self.get_source_location()
        return before_location != after_location
