from page_objects import LoginPage


def test_valid_login_and_logout(driver):
    page = LoginPage(driver).load()
    page.sign_in("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area!" in page.message()
    assert page.is_logged_in()

    page.sign_out()
    assert "You logged out of the secure area!" in page.message()
