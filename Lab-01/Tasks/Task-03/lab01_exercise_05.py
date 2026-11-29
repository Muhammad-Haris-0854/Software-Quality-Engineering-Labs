# Lab 01 - Exercise 5:Refresh Verification

from selenium import webdriver
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 01 - Exercise 5")
print("-" * 30)

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev")
time.sleep(2)

title_before = driver.title
print("Title before refresh:", title_before)

driver.refresh()
time.sleep(2)

title_after = driver.title
print("Title after refresh:", title_after)


if title_before == title_after:
    print("Title is same before and after refresh")
else:
    print("Title is different after refresh")

driver.quit()
