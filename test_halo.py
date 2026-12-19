from selenium.webdriver.common.by import By

from conftest import URL, click_button, page_shows


# ---------- Page basics ----------

def test_page_title_says_halo_health(driver):
    """When a user opens the app, the browser tab says Halo Health."""
    assert "Halo Health" in driver.title


def test_home_page_greets_user(driver):
    """When a user opens the app, they see today's health summary."""
    assert page_shows(driver, "How am I doing?")
    assert page_shows(driver, "You are okay for today.")


# ---------- Navigation ----------

def test_clicking_crew_opens_crew_page(driver):
    """When a user clicks Crew in the menu, they see the crew's readiness."""
    click_button(driver, "Crew")
    assert driver.current_url.endswith("#/crew")
    assert page_shows(driver, "4 of 4 ready")


def test_alert_bell_opens_alerts_page(driver):
    """When a user clicks the alert bell, they see the Alerts page."""
    driver.find_element(By.CSS_SELECTOR, "[aria-label='Alerts, 5 open']").click()
    assert driver.current_url.endswith("#/alerts")
    assert page_shows(driver, "No critical alerts")


# ---------- Alerts ----------

def test_acknowledging_an_alert_lowers_the_count(driver):
    """When a user acknowledges an alert, the bell shows one fewer open alert."""
    driver.get(URL + "#/alerts")
    click_button(driver, "Acknowledge")
    bell = driver.find_element(By.CSS_SELECTOR, "[aria-label^='Alerts,']")
    assert bell.get_attribute("aria-label") == "Alerts, 4 open"


# ---------- Blood pressure check-in ----------

def enter_blood_pressure(driver, top, bottom):
    """Type a blood pressure reading into the check-in form and check it."""
    driver.get(URL + "#/checkin")
    top_box, bottom_box = driver.find_elements(By.CSS_SELECTOR, "input[type='number']")
    top_box.clear()
    top_box.send_keys(top)
    bottom_box.clear()
    bottom_box.send_keys(bottom)
    click_button(driver, "Check this reading")


def test_normal_blood_pressure_says_normal(driver):
    """When a user enters a normal reading, they see it is in their normal range."""
    enter_blood_pressure(driver, "118", "76")
    assert page_shows(driver, "In your normal range")


def test_very_high_blood_pressure_shows_warning(driver):
    """When a user enters a very high reading, they see a warning to rest and repeat."""
    enter_blood_pressure(driver, "190", "120")
    assert page_shows(driver, "Very high reading")
    assert page_shows(driver, "Rest for 5 minutes and repeat now.")


def test_saving_a_reading_completes_the_task(driver):
    """When a user saves a reading, the check-in progress goes up by one."""
    enter_blood_pressure(driver, "118", "76")
    click_button(driver, "Save to my health record")
    assert page_shows(driver, "4 of 7 done")


# ---------- Settings ----------

def test_low_light_button_turns_on_low_light_setting(driver):
    """When a user taps the moon button, Low-light mode shows as on in settings."""
    driver.find_element(By.CSS_SELECTOR, "[aria-label='Toggle low-light mode']").click()
    driver.get(URL + "#/settings")
    switch = driver.find_element(By.CSS_SELECTOR, "[aria-label='Low-light mode']")
    assert switch.get_attribute("aria-checked") == "true"


def test_choosing_ppm_shows_co2_in_ppm(driver):
    """When a user picks ppm for CO2 units, the spacecraft map shows CO2 in ppm."""
    driver.get(URL + "#/settings")
    click_button(driver, "ppm")
    driver.get(URL + "#/ship")
    assert page_shows(driver, "ppm")