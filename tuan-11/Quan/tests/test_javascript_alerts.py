from page_objects import JavaScriptAlertsPage


def test_quantity_of_buttons(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.button_count() == 3


def test_js_alert_button(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.trigger("Click for JS Alert") == "I am a JS Alert"
    assert page.result("You successfully clicked an alert") == (
        "You successfully clicked an alert"
    )


def test_js_confirm_accept(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.trigger("Click for JS Confirm") == "I am a JS Confirm"
    assert page.result("You clicked: Ok") == "You clicked: Ok"


def test_js_confirm_dismiss(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.trigger("Click for JS Confirm", action="dismiss") == "I am a JS Confirm"
    assert page.result("You clicked: Cancel") == "You clicked: Cancel"


def test_js_prompt_accept_with_text(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.trigger("Click for JS Prompt", text="Hello World") == "I am a JS prompt"
    assert page.result("You entered: Hello World") == "You entered: Hello World"


def test_js_prompt_dismiss(driver):
    page = JavaScriptAlertsPage(driver).load()

    assert page.trigger("Click for JS Prompt", action="dismiss") == "I am a JS prompt"
    assert page.result("You entered: null") == "You entered: null"
