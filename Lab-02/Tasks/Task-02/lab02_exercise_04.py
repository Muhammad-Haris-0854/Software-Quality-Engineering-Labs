# Lab 02 - Exercise 4: Locate a Username Field (3+ locators)

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 02 - Exercise 4")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

# 1) by ID
user1 = driver.find_element(By.ID, "username")
print("Username field found using ID")

# 2) by NAME
user2 = driver.find_element(By.NAME, "username")
print("Username field found using NAME")

# 3) by CSS selector
user3 = driver.find_element(By.CSS_SELECTOR, "#username")
print("Username field found using CSS Selector")

# 4) by XPath
user4 = driver.find_element(By.XPATH, '//input[@id="username"]')
print("Username field found using XPath")

time.sleep(2)
driver.quit()
