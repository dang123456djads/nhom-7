

import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


class TestChallengingDOM(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.get(
            "https://the-internet.herokuapp.com/challenging_dom"
        )

    def tearDown(self):
        self.driver.quit()

    def test_heading(self):
        heading = self.driver.find_element(By.TAG_NAME, "h3")
        self.assertEqual(heading.text, "Challenging DOM")

        content = self.driver.find_element(By.ID, "content")
        self.assertTrue(content.is_displayed())

    def test_buttons(self):
        buttons = self.driver.find_elements(
            By.CSS_SELECTOR, "#content a.button"
        )
        self.assertGreaterEqual(len(buttons), 3)

        first_button = self.driver.find_element(
            By.CLASS_NAME, "button"
        )
        self.assertTrue(first_button.is_displayed())

    def test_table_rows_and_cells(self):
        rows = self.driver.find_elements(
            By.XPATH, "//table/tbody/tr"
        )
        self.assertGreater(len(rows), 0)

        table = self.driver.find_element(By.TAG_NAME, "table")
        cells = table.find_elements(By.TAG_NAME, "td")
        self.assertGreater(len(cells), 0)

    def test_edit_delete_links(self):
        edit_links = self.driver.find_elements(
            By.LINK_TEXT, "edit"
        )
        delete_links = self.driver.find_elements(
            By.PARTIAL_LINK_TEXT, "delete"
        )

        self.assertGreater(len(edit_links), 0)
        self.assertGreater(len(delete_links), 0)

    def test_button_click(self):
        button = self.driver.find_element(
            By.CSS_SELECTOR, "a.button"
        )
        old_url = self.driver.current_url
        button.click()

        self.assertEqual(self.driver.current_url, old_url)

    def test_refresh(self):
        old_title = self.driver.title
        self.driver.refresh()

        self.assertEqual(self.driver.title, old_title)

        table = self.driver.find_element(
            By.CSS_SELECTOR, "#content table"
        )
        self.assertTrue(table.is_displayed())

    def test_missing_element(self):
        with self.assertRaises(NoSuchElementException):
            self.driver.find_element(
                By.NAME, "element-that-does-not-exist"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)

