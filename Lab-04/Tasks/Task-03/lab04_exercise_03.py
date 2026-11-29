# Lab 04 - Exercise 3: Prompt Dialog

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 04 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)

    prompt.send_keys("Muhammad Haris")
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)

    if "Muhammad Haris" in result.text:
        print("Name appears in the response text")
    else:
        print("Name not found in the response text")

finally:
    driver.quit()
