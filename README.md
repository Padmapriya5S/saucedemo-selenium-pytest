# SauceDemo Selenium Pytest Automation

Automated end-to-end UI test suite for [SauceDemo](https://saucedemo.com) built with **Python**, **Selenium WebDriver**, **Pytest**, and **OpenPyXL**.

## Features
* **Page Object Model (POM):** Organizes locators and page actions inside a dedicated `SauceDemo` class for clean, maintainable test code.
* **Data-Driven Testing:** Reads login credentials and customer checkout details dynamically from `test_data.xlsx` using `openpyxl`.
* **Positive & Negative Validation:** Verifies successful logins, invalid login error messages, cart item counts, checkout form validation, and order confirmation.

## Project Structure
```text
saucedemo-selenium-pytest/
├── data_driven.py     # Page Object Model class and parameterized Pytest suite
├── test_data.xlsx     # Excel workbook containing 'Login' and 'Customer' test data sheets
└── README.md          # Project documentation
```

## Tech Stack
* **Language:** Python 3.x
* **Browser Automation:** Selenium WebDriver (Chrome)
* **Test Framework:** Pytest
* **Data Handling:** OpenPyXL

## Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd saucedemo-selenium-pytest
   ```

2. **Install required packages:**
   ```bash
   pip install selenium pytest openpyxl
   ```

3. **Run the automated tests:**
   ```bash
   pytest data_driven.py -v -s
   ```

## Test Coverage
* **`test_login`:** Parameterized test reading from the `Login` sheet in `test_data.xlsx` to validate valid users (`standard_user`) and verify error banners for locked-out or invalid credentials.
* **`test_customer`:** End-to-end purchase flow testing login, adding multiple products to the cart, validating cart badge count, submitting customer info from the `Customer` sheet, completing checkout, and logging out.
