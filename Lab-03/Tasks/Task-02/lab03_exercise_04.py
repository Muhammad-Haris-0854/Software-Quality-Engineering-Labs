# Lab 03 - Exercise 4: Checkbox State Verification

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 03 - Exercise 4")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

# first checkbox on the page
checkbox = driver.find_element(By.XPATH, '(//input[@type="checkbox"])[1]')

# initial state
first_state = checkbox.is_selected()
print("Initial state:", first_state)

# click once
checkbox.click()
time.sleep(1)
print("State after first click:", checkbox.is_selected())

# click again
checkbox.click()
time.sleep(1)
second_state = checkbox.is_selected()
print("State after second click:", second_state)

# check if it came back to the original state
if first_state == second_state:
    print("Checkbox returned to its original state")
else:
    print("Checkbox did not return to original state")

driver.quit()
