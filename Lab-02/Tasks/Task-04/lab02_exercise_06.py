# Lab 02 - Exercise 6: Locate a Table Cell with XPath

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 02 - Exercise 6")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/tables")
time.sleep(2)

# 2nd td inside the 3rd tr
cell = driver.find_element(By.XPATH, '//table[@id="table1"]/tbody/tr[3]/td[2]')

print("Text of 2nd td in 3rd tr:", cell.text)

driver.quit()
