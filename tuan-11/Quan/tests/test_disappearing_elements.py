from selenium.webdriver.support import expected_conditions as EC

from page_objects import DisappearingElementsPage


def test_heading_and_description(driver):
    page = DisappearingElementsPage(driver).load()

    assert page.heading() == "Disappearing Elements"
    assert page.description() == (
        "This example demonstrates when elements on a page change by "
        "disappearing/reappearing on each page load."
    )


def test_menu_contains_expected_links_and_optional_gallery(driver):
    page = DisappearingElementsPage(driver).load()

    labels = page.menu()
    assert labels[:4] == ["Home", "About", "Contact Us", "Portfolio"]


def test_reload_keeps_menu_within_supported_variants(driver):
    page = DisappearingElementsPage(driver).load()

    page.menu()
    for _ in range(5):
        page.refresh_and_wait()
        page.menu()


def test_home_link_navigates_to_the_home_page(driver):
    page = DisappearingElementsPage(driver).load()
    page.menu()

    page.click_home()
    page.wait.until(EC.url_to_be("https://the-internet.herokuapp.com/"))
    assert driver.find_element("tag name", "h1").text == "Welcome to the-internet"
