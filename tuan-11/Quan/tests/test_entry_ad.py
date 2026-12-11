from selenium.webdriver.common.by import By

from page_objects import EntryAdPage
from page_objects.locators import EntryAdLocators


def test_page_displays_description_and_reenable_link(driver):
    page = EntryAdPage(driver).load()

    assert driver.title == "The Internet"
    assert page.heading() == "Entry Ad"
    assert [paragraph.text for paragraph in driver.find_elements(
        By.CSS_SELECTOR, "#content p"
    )[:2]] == [
        "Displays an ad on page load.",
        "If closed, it will not appear on subsequent page loads.",
    ]
    assert page.restart_link_text() == "click here"


def test_modal_appears_automatically_with_expected_content(driver):
    page = EntryAdPage(driver).load()

    title, body, close_text = page.modal_content()
    assert title == "this is a modal window"
    assert body == (
        "It's commonly used to encourage a user to take an action "
        "(e.g., give their e-mail address to sign up for something or "
        "disable their ad blocker)."
    )
    assert close_text == "Close"
    assert not driver.find_element(*EntryAdLocators.FOOTER).is_displayed()


def test_close_button_dismisses_modal_and_persists_after_reload(driver):
    page = EntryAdPage(driver).load()
    page.modal()
    page.dismiss_modal()
    assert page.footer_is_visible()

    driver.refresh()
    page.wait_for_hidden_modal()


def test_clicking_underlay_dismisses_modal(driver):
    page = EntryAdPage(driver).load()
    page.modal()

    page.click_underlay()
    assert page.footer_is_visible()


def test_clicking_inside_modal_does_not_dismiss_it(driver):
    page = EntryAdPage(driver).load()
    modal = page.modal()

    page.click_inside_modal()
    assert modal.is_displayed()


def test_reenable_link_remains_available_after_dismissal(driver):
    page = EntryAdPage(driver).load()
    page.modal()
    page.dismiss_modal()

    assert page.restart_link_is_displayed()
    assert page.restart_link_text() == "click here"


def test_dismissal_persists_across_page_navigation(driver):
    page = EntryAdPage(driver).load()
    page.modal()
    page.dismiss_modal()

    driver.get(f"{EntryAdLocators.BASE_URL}/")
    assert driver.find_element(By.TAG_NAME, "h1").text == "Welcome to the-internet"
    page.open(EntryAdLocators.URL)
    page.wait_for_hidden_modal()
