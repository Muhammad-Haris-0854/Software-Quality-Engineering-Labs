# Lab 04 - Exercise 2: Confirm Dialog

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 04 - Exercise 2")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert

    print("Confirm text:", confirm.text)
    confirm.dismiss()

    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)

finally:
    driver.quit()
