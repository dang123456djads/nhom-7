from page_objects import AddRemoveElementsPage


def test_add_and_remove_elements(driver):
    page = AddRemoveElementsPage(driver).load()

    page.add_elements(2)
    assert page.delete_count() == 2

    page.delete_element()
    assert page.delete_count() == 1
    page.delete_element()
    assert page.delete_count() == 0

    driver.refresh()
    assert page.delete_count() == 0
