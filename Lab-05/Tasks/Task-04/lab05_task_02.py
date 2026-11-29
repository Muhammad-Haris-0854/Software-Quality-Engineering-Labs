# Lab 05 - Task 2: Compare Implicit Wait vs Explicit Wait (timing)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print("Name: Muhammad Haris")
print("ID: BSE-24F-618")
print("Lab 05 - Task 2")
print("-" * 30)

url = "https://demoqa.com/dynamic-properties"

# ---------- Part 1: Implicit wait ----------
driver1 = webdriver.Chrome()
try:
    driver1.implicitly_wait(10)
    driver1.get(url)

    start = time.time()
    driver1.find_element(By.ID, "visibleAfter")
    end = time.time()

    implicit_time = end - start
    print("Implicit wait time:", round(implicit_time, 2), "seconds")
finally:
    driver1.quit()

# ---------- Part 2: Explicit wait ----------
driver2 = webdriver.Chrome()
try:
    driver2.get(url)
    wait = WebDriverWait(driver2, 15)

    start = time.time()
    wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    end = time.time()

    explicit_time = end - start
    print("Explicit wait time:", round(explicit_time, 2), "seconds")
finally:
    driver2.quit()

# ---------- Comparison ----------
print("-" * 30)
print("Comparison:")
print("Implicit wait is set one time and works for all find_element calls.")
print("Explicit wait waits for one specific condition (like visible or clickable).")
