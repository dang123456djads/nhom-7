
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


class TestAddRemoveElements(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.get(
            "https://the-internet.herokuapp.com/add_remove_elements/"
        )

    def tearDown(self):
        self.driver.quit()

    # Test 1: Kiem tra tieu de trang
    def test_heading(self):
        heading = self.driver.find_element(By.TAG_NAME, "h3")
        self.assertEqual(heading.text, "Add/Remove Elements")

        content = self.driver.find_element(By.ID, "content")
        self.assertTrue(content.is_displayed())

    # Test 2: Them mot phan tu
    def test_add_element(self):
        add_button = self.driver.find_element(
            By.XPATH, "//button[text()='Add Element']"
        )
        add_button.click()

        delete_buttons = self.driver.find_elements(
            By.CLASS_NAME, "added-manually"
        )
        self.assertEqual(len(delete_buttons), 1)

    # Test 3: Xoa phan tu
    def test_delete_element(self):
        add_button = self.driver.find_element(
            By.CSS_SELECTOR, "button[onclick='addElement()']"
        )
        add_button.click()

        delete_button = self.driver.find_element(
            By.CLASS_NAME, "added-manually"
        )
        delete_button.click()

        delete_buttons = self.driver.find_elements(
            By.CLASS_NAME, "added-manually"
        )
        self.assertEqual(len(delete_buttons), 0)

    # Test 4: Refresh trang
    def test_refresh(self):
        self.driver.find_element(
            By.XPATH, "//button[text()='Add Element']"
        ).click()

        self.driver.refresh()

        delete_buttons = self.driver.find_elements(
            By.CLASS_NAME, "added-manually"
        )
        self.assertEqual(len(delete_buttons), 0)

    # Test 5: Xu ly khi khong tim thay phan tu
    def test_missing_element(self):
        with self.assertRaises(NoSuchElementException):
            self.driver.find_element(
                By.NAME, "element-that-does-not-exist"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
