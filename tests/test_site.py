import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8081")
ROLL = "125"
NAME = "Maham Maryam"
SHOT_DIR = os.environ.get("SHOT_DIR", "screenshots")


@pytest.fixture
def driver():
    opts = Options()
    opts.binary_location = "/usr/bin/chromium"
    for arg in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
                "--disable-gpu", "--window-size=1280,900"):
        opts.add_argument(arg)
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
    d.get(BASE_URL)
    yield d
    d.quit()


def test_title(driver):
    assert ROLL in driver.title


def test_heading(driver):
    heading = driver.find_element(By.ID, "heading")
    assert heading.text == NAME
    assert ROLL in driver.find_element(By.ID, "roll").text


def test_button_click(driver):
    driver.find_element(By.ID, "msg-btn").click()
    msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "message")))
    assert msg.text == "Button clicked successfully!"
    os.makedirs(SHOT_DIR, exist_ok=True)
    driver.save_screenshot(os.path.join(SHOT_DIR, "button_click.png"))


def test_text_input(driver):
    driver.find_element(By.ID, "text-input").send_keys("Hello CI/CD")
    driver.find_element(By.ID, "submit-btn").click()
    out = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "output")))
    assert out.text == "You entered: Hello CI/CD"
