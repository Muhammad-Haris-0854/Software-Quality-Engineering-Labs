from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    # Submit the form without entering any information
    submit_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "submit"))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_button
    )
    submit_button.click()

    # Check required fields using browser validation
    required_fields = ["firstName", "lastName", "userNumber"]

    for field_id in required_fields:
        field = driver.find_element(By.ID, field_id)
        is_valid = driver.execute_script(
            "return arguments[0].checkValidity();", field
        )
        message = field.get_attribute("validationMessage")

        print(f"{field_id}: valid = {is_valid}")
        if not is_valid:
            print(f"Validation message: {message}")

    # Capture the page after attempting submission
    driver.save_screenshot("task19_required_fields.png")
    print("Evidence saved: task19_required_fields.png")

finally:
    driver.quit()
