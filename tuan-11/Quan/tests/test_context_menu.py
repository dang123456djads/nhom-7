from page_objects import ContextMenuPage


def test_right_click_hot_spot_opens_alert(driver):
    page = ContextMenuPage(driver).load()

    assert page.right_click_hot_spot() == page.ALERT_TEXT
