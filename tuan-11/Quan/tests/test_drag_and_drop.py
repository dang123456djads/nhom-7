import pytest
from selenium.webdriver.common.by import By

from page_objects import DragAndDropPage
from page_objects.locators import DragAndDropLocators


@pytest.fixture
def page(driver):
    return DragAndDropPage(driver).load()


def test_page_shows_title_and_two_draggable_boxes(page, driver):
    assert driver.title == "The Internet"
    assert driver.find_element(*DragAndDropLocators.HEADING).text == "Drag and Drop"
    assert page.box_label(DragAndDropLocators.BOX_A) == "A"
    assert page.box_label(DragAndDropLocators.BOX_B) == "B"
    for box_id in (DragAndDropLocators.BOX_A, DragAndDropLocators.BOX_B):
        assert driver.find_element(By.ID, box_id).get_attribute("draggable") == "true"


@pytest.mark.parametrize(
    ("source_id", "target_id"),
    [
        (DragAndDropLocators.BOX_A, DragAndDropLocators.BOX_B),
        (DragAndDropLocators.BOX_B, DragAndDropLocators.BOX_A),
    ],
)
def test_dragging_one_box_onto_the_other_swaps_labels(page, driver, source_id, target_id):
    page.drag_box(source_id, target_id)
    page.wait_for_labels(
        {
            DragAndDropLocators.BOX_A: "B",
            DragAndDropLocators.BOX_B: "A",
        }
    )

    for box_id in (DragAndDropLocators.BOX_A, DragAndDropLocators.BOX_B):
        box = driver.find_element(By.ID, box_id)
        assert box.value_of_css_property("opacity") == "1"
        assert "over" not in box.get_attribute("class").split()


def test_dropping_box_onto_itself_does_not_change_labels(page):
    page.drag_box(DragAndDropLocators.BOX_A, DragAndDropLocators.BOX_A)

    assert page.box_label(DragAndDropLocators.BOX_A) == "A"
    assert page.box_label(DragAndDropLocators.BOX_B) == "B"


def test_reload_restores_the_original_labels(page, driver):
    page.drag_box(DragAndDropLocators.BOX_A, DragAndDropLocators.BOX_B)
    page.wait_for_labels(
        {
            DragAndDropLocators.BOX_A: "B",
            DragAndDropLocators.BOX_B: "A",
        }
    )

    driver.refresh()
    page.wait_visible((By.ID, DragAndDropLocators.BOX_A))
    page.wait_for_labels(
        {
            DragAndDropLocators.BOX_A: "A",
            DragAndDropLocators.BOX_B: "B",
        }
    )
