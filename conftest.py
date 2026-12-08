import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    d = webdriver.Chrome(options=options)
    try:
        yield d
    finally:
        d.quit()
