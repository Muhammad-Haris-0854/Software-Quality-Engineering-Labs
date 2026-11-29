# Lab 02 - Exercise 5: Find Text Inputs with CSS Selector

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 02 - Exercise 5")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(3)

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

print("Total text inputs found:", len(inputs))

for box in inputs:
    print("Input id:", box.get_attribute("id"))

driver.quit()
