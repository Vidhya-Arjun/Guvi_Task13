from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from POM.DragAndDropPage import DragAndDropPage

#Method 1 -- Using predefined Drag and Drop

def test_perform_drag_and_drop(setup):
    driver = setup
    actions = DragAndDropPage(driver)

    actions.open_page()
    before_location = actions.get_source_location()
    actions.set_source_and_target()

    assert actions.is_source_moved(before_location) ,"Source not moved, please check"


#Method 2 -- Using Mouseactions
def test_perform_DandDrop(setup):
    driver = setup
    actions = DragAndDropPage(driver)

    actions.open_page()
    before_location = actions.get_source_location()
    actions.set_source_target_for_mouseaction()

    assert actions.is_source_moved(before_location) ,"Source not moved, please check"



