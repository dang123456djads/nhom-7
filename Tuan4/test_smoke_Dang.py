
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_smoke():
  
    driver = webdriver.Chrome()

    try:
    
        driver.get("https://the-internet.herokuapp.com/")

        assert driver.title == "The Internet"

        heading = driver.find_element(By.TAG_NAME, "h1")
        # assert heading.text == "Welcome to the-internet"
        assert driver.title == "Trang web của tôi"
    finally:

        driver.quit()
