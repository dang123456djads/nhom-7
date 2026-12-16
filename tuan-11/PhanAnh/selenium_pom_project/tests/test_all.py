from pages.login_page import LoginPage
from pages.alerts_page import AlertsPage
from pages.context_menu_page import ContextMenuPage
from pages.infinite_scroll_page import InfiniteScrollPage
from pages.floating_menu_page import FloatingMenuPage
from pages.entry_ad_page import EntryAdPage
from pages.disappearing_elements_page import DisappearingElementsPage
from pages.drag_drop_page import DragDropPage


def test_login_success(driver):
    page = LoginPage(driver)
    page.load()
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_message()


def test_javascript_alerts(driver):
    page = AlertsPage(driver)
    page.load()

    page.trigger_js_alert_and_accept()
    assert page.get_result() == "You successfully clicked an alert"

    page.trigger_js_confirm_and_dismiss()
    assert page.get_result() == "You clicked: Cancel"

    page.trigger_js_prompt_and_send("Selenium Python")
    assert page.get_result() == "You entered: Selenium Python"


def test_context_menu(driver):
    page = ContextMenuPage(driver)
    page.load()
    alert_text = page.right_click_hotspot_and_accept()
    assert alert_text == "You selected a context menu"


def test_infinite_scroll(driver):
    page = InfiniteScrollPage(driver)
    page.load()
    initial = page.get_paragraph_count()
    page.scroll_down(3)
    assert page.get_paragraph_count() > initial


def test_floating_menu(driver):
    page = FloatingMenuPage(driver)
    page.load()
    page.scroll_to(1000)
    assert page.is_menu_displayed()
    page.click_home()
    assert "#home" in driver.current_url


def test_entry_ad(driver):
    page = EntryAdPage(driver)
    page.load()
    assert page.is_modal_displayed()
    assert page.close_modal()


def test_disappearing_elements(driver):
    page = DisappearingElementsPage(driver)
    page.load()
    count = page.get_menu_count()
    assert count in (4, 5)
    page.refresh_page()
    assert page.get_menu_count() in (4, 5)


def test_drag_and_drop(driver):
    page = DragDropPage(driver)
    page.load()
    page.drag_a_to_b_js()
    col_a, col_b = page.get_columns_text()
    assert col_a == "B" and col_b == "A"
