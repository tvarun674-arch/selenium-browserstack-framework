from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages import LoginPage

def test_valid_login(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    WebDriverWait(driver, 20).until(EC.url_contains("inventory.html"))
    assert driver.find_elements(By.CLASS_NAME, "inventory_item")

def test_locked_user(driver):
    LoginPage(driver).login("locked_out_user", "secret_sauce")
    error = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="error"]'))
    )
    assert "locked out" in error.text.lower()
