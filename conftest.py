import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://jolie2712.github.io/halo-health/"


@pytest.fixture
def driver():
    """Open a fresh Chrome window for each test, then close it afterwards."""
    browser = webdriver.Chrome()
    browser.get(URL)
    yield browser  # the test runs here
    browser.quit()


def click_button(driver, label):
    """Click the button whose text is exactly `label`."""
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, f"//button[normalize-space()='{label}']"))
    )
    button.click()


def page_shows(driver, text, seconds=5):
    """Return True if `text` appears anywhere on the page within a few seconds."""
    try:
        WebDriverWait(driver, seconds).until(
            lambda d: text in d.find_element(By.TAG_NAME, "body").text
        )
        return True
    except TimeoutException:
        return False