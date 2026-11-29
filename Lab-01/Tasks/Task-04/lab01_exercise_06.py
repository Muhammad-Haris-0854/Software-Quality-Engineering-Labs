# Lab 01 - Exercise 6: Complete Navigation Test

from selenium import webdriver
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 01 - Exercise 6")
print("-" * 30)

driver = webdriver.Chrome()
driver.maximize_window()

# first website
driver.get("https://www.google.com")
print("First website title:", driver.title)
print("First website url:", driver.current_url)
time.sleep(2)

# second website
driver.get("https://www.github.com")
print("Second website title:", driver.title)
print("Second website url:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
print("Title after back:", driver.title)

driver.forward()
time.sleep(2)
print("Title after forward:", driver.title)

driver.refresh()
time.sleep(2)
print("Title after refresh:", driver.title)

driver.quit()
