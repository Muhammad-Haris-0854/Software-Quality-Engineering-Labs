from selenium import webdriver
import time

# Open Chrome
driver = webdriver.Chrome()

# Websites to visit
websites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "github": "https://github.com"
}

try:
    driver.maximize_window()

    # Visit each website and save its screenshot
    for name, url in websites.items():
        driver.get(url)
        time.sleep(3)  # Wait for the page to load

        filename = f"{name}_screenshot.png"
        driver.save_screenshot(filename)
        print(f"Screenshot saved: {filename}")

finally:
    driver.quit()
