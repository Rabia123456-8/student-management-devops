import os
import time
import uuid
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

APP_URL = os.getenv("APP_URL", "http://localhost:5000")


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-proxy-server")
    options.add_argument("--proxy-bypass-list=*")
    options.add_argument("--ignore-certificate-errors")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def wait_for_app():
    import urllib.request

    for _ in range(30):
        try:
            urllib.request.urlopen(APP_URL + "/health", timeout=3)
            return
        except Exception:
            time.sleep(2)

    raise RuntimeError("Application did not become ready")


def test_homepage_loads(browser):
    wait_for_app()
    browser.get(APP_URL)
    assert "Student Management System" in browser.title
    assert browser.find_element(By.ID, "students-table").is_displayed()


def test_add_student(browser):
    wait_for_app()
    browser.get(APP_URL)
    email = f"selenium-{uuid.uuid4().hex[:8]}@example.com"
    browser.find_element(By.NAME, "name").send_keys("Selenium Test Student")
    browser.find_element(By.NAME, "email").send_keys(email)
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    WebDriverWait(browser, 10).until(
        lambda d: "Student added successfully!" in d.page_source
    )
    assert email in browser.page_source
