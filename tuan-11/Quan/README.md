# Week 11 Selenium tests

The functional tests use the Page Object Model:

- `page_objects/base_page.py`: shared browser and wait operations.
- `page_objects/locators.py`: centralized page locators and URLs.
- `page_objects/*_pages.py`: page-specific interactions, including login and
  the T6–T10 features.
- `tests/`: pytest scenarios.
- `conftest.py`: shared Chrome/Remote WebDriver options and failure screenshots.

Run the suite from this directory:

```powershell
python -m pytest -v
```

Optional browser modes:

```powershell
python -m pytest -v --headless
python -m pytest -v --remote-url http://localhost:4444/wd/hub
```

The live Entry Ad page's re-enable link currently sends a request to `/entry-ad`,
which returns HTTP 404. Its test therefore verifies that the link remains
available after dismissing the modal instead of asserting that the site reopens it.

Vietnamese guides:

- [HUONG_DAN_CHAY.md](HUONG_DAN_CHAY.md): setup and run the test suite.
- [GIAI_THICH_DU_AN.md](GIAI_THICH_DU_AN.md): project flow, test coverage, and a
  step-by-step reading guide.
