import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# Start Chrome
driver = webdriver.Chrome()
# Open CSV file
with open('logins.csv') as file:
   reader = csv.DictReader(file)
   for row in reader:
       driver.get("https://practicetestautomation.com/practice-test-login/")
       time.sleep(1)
       # Enter username and password
       driver.find_element(By.ID, "username").send_keys(row['username'])
       driver.find_element(By.ID, "password").send_keys(row['password'])
       driver.find_element(By.ID, "submit").click()
       time.sleep(2)
       # Check login result
       if "logged-in-successfully" in driver.current_url:
           print(f"✅ Login succeeded for: {row['username']}")
           # Optional: logout if needed
           driver.get("https://practicetestautomation.com/practice-test-login/")
       else:
           print(f"❌ Login failed for: {row['username']}")
driver.quit()