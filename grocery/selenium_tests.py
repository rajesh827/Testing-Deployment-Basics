from pathlib import Path
import shutil
from unittest import SkipTest

from django.contrib.staticfiles.testing import StaticLiveServerTestCase

try:
    from selenium import webdriver
    from selenium.common.exceptions import WebDriverException
    from selenium.webdriver.common.by import By
    from selenium.webdriver.firefox.options import Options
    from selenium.webdriver.firefox.service import Service
except ImportError:  # pragma: no cover - import guard for local environments
    webdriver = None
    WebDriverException = Exception
    Options = None
    Service = None
    By = None


SCREENSHOT_DIR = Path(__file__).resolve().parents[2] / "media" / "images"


def get_firefox_binary():
    """Use the real Firefox binary on Ubuntu snap installs."""
    candidates = [
        Path("/snap/firefox/current/usr/lib/firefox/firefox"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    return shutil.which("firefox")


class NoteSeleniumTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        if webdriver is None:
            raise SkipTest(
                "selenium is not installed in the current environment.")

        browser_binary = get_firefox_binary()
        geckodriver_binary = shutil.which("geckodriver")
        if not browser_binary:
            raise SkipTest("Firefox is not installed on this machine.")
        if not geckodriver_binary:
            raise SkipTest("geckodriver is not installed on this machine.")

        options = Options()
        options.add_argument("-headless")
        options.binary_location = browser_binary

        try:
            cls.browser = webdriver.Firefox(
                options=options,
                service=Service(executable_path=geckodriver_binary),
            )
        except WebDriverException as exc:
            raise SkipTest(f"Firefox browser is not available: {exc}") from exc

        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.quit()
        super().tearDownClass()

    def test_notes_can_be_created(self):
        self.browser.get(self.live_server_url)

        self.browser.find_element(By.ID, "id_title").send_keys("Selenium Note")
        self.browser.find_element(By.ID, "id_description").send_keys(
            "This note was created by Selenium for Suhan Khadka."
        )
        self.browser.find_element(By.ID, "create-note-button").click()

        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Selenium Note", page_text)
        self.browser.save_screenshot(
            str(SCREENSHOT_DIR / "q3_selenium_note_created.png")
        )

    def test_error_occurs_if_description_is_less_than_10_chars_long(self):
        self.browser.get(self.live_server_url)

        self.browser.find_element(By.ID, "id_title").send_keys("Bad Note")
        self.browser.find_element(By.ID, "id_description").send_keys("short")
        self.browser.find_element(By.ID, "create-note-button").click()

        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn(
            "Description must be at least 10 characters long.",
            page_text,
        )
        self.browser.save_screenshot(
            str(SCREENSHOT_DIR / "q3_selenium_validation_error.png")
        )
