import pytest

from page_objects import FloatingMenuPage


@pytest.fixture
def page(driver):
    page = FloatingMenuPage(driver).load()
    menu = page.menu()
    page.wait_for_menu_in_viewport(menu)
    return page


def test_open_correct_page(driver):
    page = FloatingMenuPage(driver).load()

    assert driver.current_url == "https://the-internet.herokuapp.com/floating_menu#about"
    assert page.heading() == "Floating Menu"


def test_menu_is_displayed_on_load(page):
    menu = page.menu()
    position = page.menu_position(menu)

    assert menu.is_displayed()
    assert position["scroll_y"] == 0
    assert page.in_viewport(position)


def test_menu_has_expected_links(page):
    links = page.menu_links()

    assert [link.text.strip() for link in links] == page.EXPECTED_LABELS
    for label, link in zip(page.EXPECTED_LABELS, links):
        assert link.is_displayed()
        assert link.get_attribute("href") == (
            f"https://the-internet.herokuapp.com/floating_menu#{label.lower()}"
        )


def test_menu_follows_when_scrolling_down(page):
    menu = page.menu()
    previous = page.menu_position(menu)
    page_height = page.page_height()
    offsets = []

    for name, target_y in (("middle", page_height // 2), ("bottom", page_height)):
        scroll_y = page.scroll_to(target_y)
        assert scroll_y > previous["scroll_y"]

        position = page.wait_for_menu_in_viewport(menu)
        assert menu.is_displayed()
        assert position["page_top"] > previous["page_top"], (
            f"Menu did not move with scrolling to {name}"
        )
        offsets.append(position["top"])
        previous = position

    assert abs(offsets[0] - offsets[1]) <= page.TOLERANCE_PX


def test_menu_returns_when_scrolling_back_to_top(page):
    menu = page.menu()
    initial = page.menu_position(menu)

    page.scroll_to(page.page_height())
    page.wait_for_menu_in_viewport(menu)
    assert page.scroll_to(0) == 0
    position = page.wait_for_menu_in_viewport(menu)

    assert abs(position["page_top"] - initial["page_top"]) <= page.TOLERANCE_PX
    assert menu.is_displayed()


def test_click_links_while_scrolled(page, driver):
    menu = page.menu()
    page.scroll_to(page.page_height())
    page.wait_for_menu_in_viewport(menu)

    for label in page.EXPECTED_LABELS:
        page.click_link(label)
        assert driver.current_url == (
            f"https://the-internet.herokuapp.com/floating_menu#{label.lower()}"
        )
        page.wait_for_menu_in_viewport(menu)
        assert menu.is_displayed()


def test_screenshots(driver, screenshot_dir):
    page = FloatingMenuPage(driver).load()
    menu = page.menu()
    page.wait_for_menu_in_viewport(menu)
    page.scroll_to(page.page_height())
    page.wait_for_menu_in_viewport(menu)

    window_path = screenshot_dir / "floating_menu_window_bottom.png"
    assert driver.save_screenshot(str(window_path))

    element_path = screenshot_dir / "floating_menu_element.png"
    assert menu.screenshot(str(element_path))

    for path in (window_path, element_path):
        assert path.exists()
        data = path.read_bytes()
        assert data
        assert data.startswith(b"\x89PNG")
