# Lab 05 - Task 1: Use explicit wait on each dynamic button

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 05 - Task 1")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    btn1 = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    print("Button 1 (Will enable 5 seconds) is clickable now")
    btn1.click()
    print("Button 1 clicked")
    btn2 = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    print("Button 2 (Visible After 5 Seconds) is visible now")
    btn2.click()
    print("Button 2 clicked")

    btn3 = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    print("Color change button is visible:", btn3.text)

finally:
    driver.quit()
