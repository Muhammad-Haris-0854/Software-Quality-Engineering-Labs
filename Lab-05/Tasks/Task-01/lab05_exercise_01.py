# Lab 05 - Exercise 1: Implicit Wait

from selenium import webdriver
from selenium.webdriver.common.by import By

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 05 - Exercise 1")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)

finally:
    driver.quit()
