# Name: Muhammad Haris
# ID: BSE-24F-618
# Lab 02 - Exercise 3: Count Links on Wikipedia

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 02 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
time.sleep(2)

links = driver.find_elements(By.TAG_NAME, "a")

print("Total links found:", len(links))

driver.quit()
