# Lab 04 - Exercise 1: Simple Alert

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 04 - Exercise 1")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "alertButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")

finally:
    driver.quit()
