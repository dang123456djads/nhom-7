from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MSG = (By.ID, "flash")


class AlertsLocators:
    JS_ALERT_BTN = (By.XPATH, "//button[text()='Click for JS Alert']")
    JS_CONFIRM_BTN = (By.XPATH, "//button[text()='Click for JS Confirm']")
    JS_PROMPT_BTN = (By.XPATH, "//button[text()='Click for JS Prompt']")
    RESULT_TEXT = (By.ID, "result")


class ContextMenuLocators:
    HOT_SPOT = (By.ID, "hot-spot")


class InfiniteScrollLocators:
    PARAGRAPHS = (By.CSS_SELECTOR, ".jscroll-added")


class FloatingMenuLocators:
    MENU = (By.ID, "menu")
    HOME_LINK = (By.LINK_TEXT, "Home")


class EntryAdLocators:
    MODAL = (By.ID, "modal")
    CLOSE_BTN = (By.CSS_SELECTOR, ".modal-footer p")


class DisappearingElementsLocators:
    MENU_ITEMS = (By.CSS_SELECTOR, ".example ul li")
    GALLERY_LINK = (By.LINK_TEXT, "Gallery")


class DragDropLocators:
    COLUMN_A = (By.ID, "column-a")
    COLUMN_B = (By.ID, "column-b")
