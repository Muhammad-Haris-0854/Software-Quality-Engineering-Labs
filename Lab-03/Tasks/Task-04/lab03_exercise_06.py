# Lab 03 - Exercise 6: Dropdown Selection

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 03 - Exercise 6")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dropdown")
time.sleep(2)

dropdown = driver.find_element(By.ID, "dropdown")
select = Select(dropdown)


select.select_by_visible_text("Option 1")
time.sleep(1)
print("Selected by text:", select.first_selected_option.text)


select.select_by_index(2)
time.sleep(1)
print("Selected by index:", select.first_selected_option.text)
select.select_by_value("1")
time.sleep(1)
print("Selected by value:", select.first_selected_option.text)

driver.quit()
