from selenium import webdriver
print("Dang khoi dong Chrome...")
driver = webdriver.Chrome()
print("Dang mo The Internet...")
driver.get("https://the-internet.herokuapp.com/")
print("Page title:", driver.title)
driver.quit()
print("TEST HOAN TAT")