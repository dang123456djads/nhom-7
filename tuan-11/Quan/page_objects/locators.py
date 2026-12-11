from selenium.webdriver.common.by import By


class LoginLocators:
    URL = "https://the-internet.herokuapp.com/login"
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH = (By.ID, "flash")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")


class AddRemoveLocators:
    URL = "https://the-internet.herokuapp.com/add_remove_elements/"
    ADD = (By.XPATH, "//button[normalize-space()='Add Element']")
    DELETE = (By.CLASS_NAME, "added-manually")


class ChallengingDOMLocators:
    URL = "https://the-internet.herokuapp.com/challenging_dom"
    LEFT_BUTTONS = (By.CSS_SELECTOR, "div.large-2.columns a.button")
    TABLE = (By.TAG_NAME, "table")
    CANVAS = (By.ID, "canvas")


class ContextMenuLocators:
    URL = "https://the-internet.herokuapp.com/context_menu"
    HOT_SPOT = (By.ID, "hot-spot")


class JavaScriptAlertsLocators:
    URL = "https://the-internet.herokuapp.com/javascript_alerts"
    BUTTONS = (By.TAG_NAME, "button")
    RESULT = (By.ID, "result")


class FloatingMenuLocators:
    BASE_URL = "https://the-internet.herokuapp.com/floating_menu"
    URL = BASE_URL + "#about"
    MENU = (By.ID, "menu")
    LINKS = (By.CSS_SELECTOR, "#menu a")
    HEADING = (By.CSS_SELECTOR, ".example h3")


class InfiniteScrollLocators:
    URL = "https://the-internet.herokuapp.com/infinite_scroll"
    PARAGRAPH = (By.CSS_SELECTOR, ".jscroll-added")
    LOADING = (By.CSS_SELECTOR, ".jscroll-loading")
    NEXT_PAGE_LINK = (By.CSS_SELECTOR, ".scroll a[href*='/infinite_scroll/']")
    HEADING = (By.CSS_SELECTOR, ".example h3")
    CONTAINER = (By.CSS_SELECTOR, ".scroll")


class EntryAdLocators:
    BASE_URL = "https://the-internet.herokuapp.com"
    URL = f"{BASE_URL}/entry_ad"
    HEADING = (By.CSS_SELECTOR, "#content h3")
    MODAL = (By.ID, "modal")
    MODAL_TITLE = (By.CSS_SELECTOR, ".modal-title h3")
    MODAL_BODY = (By.CSS_SELECTOR, ".modal-body")
    MODAL_CLOSE = (By.CSS_SELECTOR, "#modal .modal-footer p")
    UNDERLAY = (By.CSS_SELECTOR, "#modal .underlay")
    FOOTER = (By.ID, "page-footer")
    RESTART = (By.ID, "restart-ad")


class DisappearingElementsLocators:
    URL = "https://the-internet.herokuapp.com/disappearing_elements"
    HEADING = (By.CSS_SELECTOR, "#content h3")
    DESCRIPTION = (By.CSS_SELECTOR, "#content p")
    LINKS = (By.CSS_SELECTOR, "#content ul li a")


class DragAndDropLocators:
    URL = "https://the-internet.herokuapp.com/drag_and_drop"
    HEADING = (By.CSS_SELECTOR, "#content h3")
    BOX_A = "column-a"
    BOX_B = "column-b"
