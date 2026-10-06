from selenium import webdriver

def test_open_website():
    driver = webdriver.Chrome()

    driver.get("https://the-internet.herokuapp.com/")

    assert "The Internet" in driver.title

    driver.quit()