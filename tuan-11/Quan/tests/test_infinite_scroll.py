import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from page_objects import InfiniteScrollPage
from page_objects.locators import InfiniteScrollLocators


@pytest.fixture
def page(driver):
    return InfiniteScrollPage(driver)


@pytest.fixture
def opened_page(page):
    page.load()
    return page.wait_for_page()


def test_open_correct_page(page):
    page.load()

    assert page.driver.current_url == InfiniteScrollLocators.URL
    assert page.wait_visible(InfiniteScrollLocators.HEADING).text == "Infinite Scroll"
    assert page.find(InfiniteScrollLocators.CONTAINER).is_displayed()


def test_initial_content_is_displayed(page, opened_page):
    assert page.scroll_y() == 0
    paragraphs = page.paragraphs()
    assert len(paragraphs) >= 1

    for paragraph in paragraphs:
        assert paragraph.text.strip()
        assert paragraph.is_displayed()
    assert page.is_in_viewport(paragraphs[0])

    next_links = page.find_all(InfiniteScrollLocators.NEXT_PAGE_LINK)
    assert next_links
    assert not any(link.is_displayed() for link in next_links)


def test_no_new_content_without_scrolling(page, opened_page):
    with pytest.raises(TimeoutException):
        WebDriverWait(page.driver, 3, poll_frequency=0.25).until(
            lambda browser: len(page.paragraphs()) > opened_page
        )

    assert len(page.paragraphs()) == opened_page


def test_scroll_to_bottom(page, opened_page):
    assert page.scroll_y() == 0
    position = page.scroll_to_bottom()

    assert position["y"] > 0
    assert position["y"] + position["viewport"] >= position["height"] - 2


def test_paragraph_count_increases_after_scroll(page, opened_page):
    height_before = page.page_height()

    paragraphs = page.scroll_and_wait_for_more(opened_page)
    assert len(paragraphs) > opened_page
    assert page.page_height() > height_before


def test_new_content_is_displayed(page, opened_page):
    old_texts = {paragraph.text.strip() for paragraph in page.paragraphs()}

    paragraphs = page.scroll_and_wait_for_more(opened_page)
    new_paragraphs = paragraphs[opened_page:]
    assert new_paragraphs

    for paragraph in new_paragraphs:
        assert paragraph.text.strip()
        assert paragraph.text.strip() not in old_texts
        assert paragraph.is_displayed()

    page.driver.execute_script(
        "arguments[0].scrollIntoView({block:'start'});", new_paragraphs[0]
    )
    assert page.is_in_viewport(new_paragraphs[0])


def test_load_more_through_multiple_scrolls(page, opened_page):
    first_paragraph = page.paragraphs()[0]
    first_text = first_paragraph.text.strip()
    previous_count = opened_page

    for _ in range(3):
        height_before = page.page_height()
        paragraphs = page.scroll_and_wait_for_more(previous_count)
        assert len(paragraphs) > previous_count
        assert page.page_height() > height_before
        assert all(paragraph.text.strip() for paragraph in paragraphs[previous_count:])
        previous_count = len(paragraphs)

    assert previous_count >= opened_page + 3
    assert first_paragraph.is_displayed()
    assert first_paragraph.text.strip() == first_text


def test_screenshots(page, opened_page, screenshot_dir):
    top_path = screenshot_dir / "infinite_scroll_window_top.png"
    assert page.driver.save_screenshot(str(top_path))

    paragraphs = page.scroll_and_wait_for_more(opened_page)
    newest = paragraphs[-1]
    page.driver.execute_script(
        "arguments[0].scrollIntoView({block:'start'});", newest
    )

    bottom_path = screenshot_dir / "infinite_scroll_window_after_scroll.png"
    assert page.driver.save_screenshot(str(bottom_path))
    element_path = screenshot_dir / "infinite_scroll_newest_paragraph.png"
    assert newest.screenshot(str(element_path))

    for path in (top_path, bottom_path, element_path):
        assert path.exists()
        data = path.read_bytes()
        assert data
        assert data.startswith(b"\x89PNG")
