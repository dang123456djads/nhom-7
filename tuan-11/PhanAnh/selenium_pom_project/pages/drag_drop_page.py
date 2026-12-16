from pages.base_page import BasePage
from locators.locators import DragDropLocators


class DragDropPage(BasePage):
    URL = "https://the-internet.herokuapp.com/drag_and_drop"

    def load(self):
        self.open(self.URL)

    def get_columns_text(self):
        col_a = self.get_text(DragDropLocators.COLUMN_A)
        col_b = self.get_text(DragDropLocators.COLUMN_B)
        return col_a, col_b

    def drag_a_to_b_js(self):
        col_a = self.find_visible(DragDropLocators.COLUMN_A)
        col_b = self.find_visible(DragDropLocators.COLUMN_B)
        js = """
        const source = arguments[0], target = arguments[1];
        const dataTransfer = new DataTransfer();
        source.dispatchEvent(new DragEvent('dragstart', { dataTransfer }));
        target.dispatchEvent(new DragEvent('drop', { dataTransfer }));
        source.dispatchEvent(new DragEvent('dragend', { dataTransfer }));
        """
        self.driver.execute_script(js, col_a, col_b)
