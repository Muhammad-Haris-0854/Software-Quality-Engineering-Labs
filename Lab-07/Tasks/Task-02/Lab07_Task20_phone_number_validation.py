from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    # Find the phone number field
    phone = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "userNumber"))
    )

    # Enter letters and numbers to test the field
    test_value = "abc123xyz"
    phone.clear()
    phone.send_keys(test_value)

    actual_value = phone.get_attribute("value")
    print("Entered value:", test_value)
    print("Value accepted by field:", actual_value)

    # Report what the website actually does
    if actual_value.isdigit():
        print("PASS: The field contains digits only.")
    else:
        print("OBSERVATION: Alphabetical characters were not blocked by the field.")

    # Save evidence
    driver.save_screenshot("task20_phone_validation.png")
    print("Evidence saved: task20_phone_validation.png")

finally:
    driver.quit()
