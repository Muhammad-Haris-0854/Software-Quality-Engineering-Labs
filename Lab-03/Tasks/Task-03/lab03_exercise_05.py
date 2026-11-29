# Lab 03 - Exercise 5: Radio Button Selection

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 03 - Exercise 5")
print("-" * 30)

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(3)

# the three gender radio inputs
male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

# their labels (we click labels because the inputs are hidden)
male_label = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
female_label = driver.find_element(By.XPATH, '//label[@for="gender-radio-2"]')

driver.execute_script("arguments[0].scrollIntoView();", male_label)
time.sleep(1)

male_label.click()
time.sleep(1)
print("After selecting Male:")
print("Male selected:", male.is_selected())
print("Female selected:", female.is_selected())
print("Other selected:", other.is_selected())

female_label.click()
time.sleep(1)
print("After selecting Female:")
print("Male selected:", male.is_selected())
print("Female selected:", female.is_selected())
print("Other selected:", other.is_selected())

driver.quit()
