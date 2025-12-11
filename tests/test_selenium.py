from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def test_button_text():
    """Test that button text is present on page"""
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost:5000")

        # Wait for button to be present
        button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "hello-btn"))
        )

        # Check button text
        assert button.text == "Click Me", f"Expected 'Click Me', got '{button.text}'"
        print("✓ Button text is correct")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_button_text()
