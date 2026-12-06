"""
Task 21 template: Test mismatched password and confirmation fields.

IMPORTANT:
The DemoQA Automation Practice Form used in Lab 07 does not provide
password and confirm-password fields. This script is a template for a
registration page that has fields with IDs "password" and
"confirmPassword". Replace the URL and IDs with those of your actual form.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

FORM_URL = "https://example.com/register"  # Replace with your registration form URL

driver = webdriver.Chrome()

try:
    driver.get(FORM_URL)
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Update these IDs if your form uses different field IDs
    password = wait.until(
        EC.presence_of_element_located((By.ID, "password"))
    )
    confirm_password = wait.until(
        EC.presence_of_element_located((By.ID, "confirmPassword"))
    )

    # Enter different passwords
    password.send_keys("Password123")
    confirm_password.send_keys("Different123")

    # Submit the form (update the locator if necessary)
    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Look for a page validation message (update selector if needed)
    try:
        error = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".error, .invalid-feedback, [role='alert']")
            )
        )
        print("Validation message:", error.text)
    except TimeoutException:
        print("No visible error message found. Check the form's validation behavior.")

    driver.save_screenshot("task21_password_mismatch.png")
    print("Evidence saved: task21_password_mismatch.png")

except (TimeoutException, NoSuchElementException) as error:
    print("The form URL or field locator must be updated:", error)

finally:
    driver.quit()
