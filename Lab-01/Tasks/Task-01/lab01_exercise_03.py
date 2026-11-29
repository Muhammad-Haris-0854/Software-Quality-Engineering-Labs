# Lab 01 - Exercise 3: Three Website Navigation

from selenium import webdriver
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 01 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()

# website 1
driver.get("https://www.google.com")
print("Website 1 title:", driver.title)
print("Website 1 url:", driver.current_url)
time.sleep(2)

# website 2
driver.get("https://www.github.com")
print("Website 2 title:", driver.title)
print("Website 2 url:", driver.current_url)
time.sleep(2)

# website 3
driver.get("https://www.selenium.dev")
print("Website 3 title:", driver.title)
print("Website 3 url:", driver.current_url)
time.sleep(2)

# back 2 times
driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("After back twice:", driver.title)

# forward 1 time
driver.forward()
time.sleep(2)
print("After forward once:", driver.title)

driver.quit()
