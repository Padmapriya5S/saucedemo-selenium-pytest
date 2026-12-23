from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time
import openpyxl

workbook = openpyxl.load_workbook("test_data.xlsx")

login_sheet = workbook["Login"]
login_data = []
for row in range(2, login_sheet.max_row + 1):
    username = login_sheet.cell(row=row, column=1).value or ""
    password = login_sheet.cell(row=row, column=2).value or ""
    login_data.append((username, password))

customer_sheet = workbook["Customer"]
cust_data = []
for row in range(2, customer_sheet.max_row + 1):
    first_name = customer_sheet.cell(row, 1).value or ""
    last_name = customer_sheet.cell(row, 2).value or ""
    postal_code = customer_sheet.cell(row, 3).value or ""
    cust_data.append((first_name, last_name, postal_code))

print("Login Data:", login_data)
print("Customer Data:", cust_data)

workbook.close()


# =================================
# PAGE OBJECT MODEL CLASS
# =================================

class SauceDemo:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "user-name"))).send_keys(username)
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.NAME, "password"))).send_keys(password)
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "submit-button"))).click()
        time.sleep(2)

    def add_to_cart(self):
        self.wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
        ).click()

    # Add second product
        self.wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        )
    ).click()

    # Wait until cart badge displays 2
        badge = self.wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

        count = badge.text

        assert count == "2", "Items not added to cart!"

        print("Items added to cart successfully!")
    def open_cart(self):
        self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_link"))).click()
        time.sleep(2)

    def checkout(self):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "checkout"))).click()
        time.sleep(2)

    def customer_info(self, first_name, last_name, postal_code):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "firstName"))).send_keys(first_name)
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.NAME, "lastName"))).send_keys(last_name)
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.NAME, "postalCode"))).send_keys(str(postal_code))
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "submit-button"))).click()
        time.sleep(2)

    def finish(self):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "finish"))).click()
        time.sleep(2)

    def back_to_home(self):
        self.wait.until(EC.visibility_of_element_located((By.ID, "back-to-products"))).click()
        time.sleep(2)

    def logout(self):
        self.wait.until(EC.visibility_of_element_located((By.ID, "react-burger-menu-btn"))).click()
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.ID, "logout_sidebar_link"))).click()
        time.sleep(2)


# =================================
# PYTEST TEST FUNCTIONS
# =================================

@pytest.mark.parametrize("username, password", login_data)
def test_login(username, password):
    driver = webdriver.Chrome()
    try:
        driver.maximize_window()
        driver.get("https://saucedemo.com")

        c = SauceDemo(driver)
        c.login(username, password)

        if "inventory.html" in driver.current_url:
            assert "inventory.html" in driver.current_url
            print(f"{username} - LOGIN SUCCESS")
        else:
            error = driver.find_element(By.XPATH, "//h3[@data-test='error']").text
            assert error != ""
            if "Username and password do not match" in error:
                print(f"{username} - WRONG PASSWORD / INVALID LOGIN VERIFIED")
            else:
                print(f"{username} - INVALID LOGIN VERIFIED: {error}")
    finally:
        driver.quit()


@pytest.mark.parametrize("first_name, last_name, postal_code", cust_data)
def test_customer(first_name, last_name, postal_code):
    driver = webdriver.Chrome()
    try:
        driver.maximize_window()
        driver.get("https://saucedemo.com")

        c = SauceDemo(driver)
        c.login("standard_user", "secret_sauce")
        assert "inventory.html" in driver.current_url

        c.add_to_cart()
        c.open_cart()
        c.checkout()
        c.customer_info(first_name, last_name, postal_code)

        if "checkout-step-two.html" in driver.current_url:
            print("Customer Details Accepted")
            c.finish()
            confirmation = driver.find_element(By.CLASS_NAME, "complete-header").text
            assert confirmation == "Thank you for your order!"
            print("ORDER SUCCESSFUL")
            c.back_to_home()
            c.logout()
        else:
            error = driver.find_element(By.XPATH, "//h3[@data-test='error']").text
            print("CUSTOMER DETAILS REJECTED:", error)
    finally:
        driver.quit()
