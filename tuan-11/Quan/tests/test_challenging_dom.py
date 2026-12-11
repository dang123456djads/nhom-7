from page_objects import ChallengingDOMPage


def test_three_left_buttons_and_first_button_id_changes(driver):
    page = ChallengingDOMPage(driver).load()

    initial_ids = page.left_button_ids()
    assert len(initial_ids) == 3

    page.click_left_button()
    updated_ids = page.left_button_ids()
    assert len(updated_ids) == 3
    assert initial_ids[0] != updated_ids[0]


def test_table_edit_and_delete_actions(driver):
    page = ChallengingDOMPage(driver).load()

    assert page.table_is_displayed()
    page.click_table_action("Iuvaret2", "edit")
    assert driver.current_url.endswith("#edit")

    page.click_table_action("Iuvaret2", "delete")
    assert driver.current_url.endswith("#delete")


def test_canvas_answer_is_present(driver):
    page = ChallengingDOMPage(driver).load()

    assert page.canvas_is_displayed()
    answer = page.canvas_answer()
    assert answer is not None
    assert answer.isdigit()
