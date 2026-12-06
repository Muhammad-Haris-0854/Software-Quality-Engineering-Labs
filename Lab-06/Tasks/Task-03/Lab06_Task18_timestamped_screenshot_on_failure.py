import unittest
from datetime import datetime
from pathlib import Path
from selenium import webdriver


class ScreenshotTestResult(unittest.TextTestResult):
    """Save a timestamped screenshot whenever a test fails or errors."""

    def _save_failure_screenshot(self, test):
        driver = getattr(test, "driver", None)

        if driver is not None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            filename = Path(f"failure_{timestamp}.png")

            try:
                driver.save_screenshot(str(filename))
                print(f"Failure screenshot saved: {filename}")
            except Exception as error:
                print(f"Could not save screenshot: {error}")

    def addFailure(self, test, err):
        self._save_failure_screenshot(test)
        super().addFailure(test, err)

    def addError(self, test, err):
        self._save_failure_screenshot(test)
        super().addError(test, err)


class WebsiteTests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_google_title(self):
        self.driver.get("https://www.google.com")
        # Change this expected text to create a failure and test screenshot capture
        self.assertIn("Google", self.driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    runner = unittest.TextTestRunner(
        resultclass=ScreenshotTestResult,
        verbosity=2
    )
    unittest.main(testRunner=runner)
