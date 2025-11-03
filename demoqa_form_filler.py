from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# === 1. Chrome Options (GUI mode + Arch stability) ===
options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-setuid-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--disable-features=NetworkService")
options.add_argument("--disable-infobars")
options.add_argument("--disable-extensions")
options.add_argument("--disable-popup-blocking")
options.add_argument("--disable-notifications")
options.add_argument("--no-first-run")
options.add_argument("--no-default-browser-check")
options.add_argument("--start-maximized")

# === 3. Initialize Driver ===
service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.set_page_load_timeout(300)
wait = WebDriverWait(driver, 15)

try:
    # === 4. Navigate to DemoQA Form ===
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)

    # === 5. Fill Fields ===

    # By ID
    first_name = wait.until(EC.presence_of_element_located((By.ID, "firstName")))
    first_name.send_keys("Shrinidhi")

    # By ID
    last_name = driver.find_element(By.ID, "lastName")
    last_name.send_keys("Upadhyaya")

    # By CSS Selector
    email = driver.find_element(By.CSS_SELECTOR, "input[id='userEmail']")
    email.send_keys("shrini.devops@gmail.com")

    # By XPath
    gender = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
    gender.click()

    # ✅ Correct phone number field
    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys("7204200386")

    # ✅ Add address (By ID)
    address = driver.find_element(By.ID, "currentAddress")
    address.send_keys("Sahyadri College of Engineering & Management, Mangaluru")

    # === 6. Scroll + JavaScript click to handle overlay ads ===
    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", submit_btn)

    # === 7. Wait for modal & print confirmation ===
    modal = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "modal-content")))
    print("\n=== ✅ FORM SUBMITTED SUCCESSFULLY ===")
    print(modal.text)

except Exception as e:
    print("\n⚠️  Error occurred:", e)

finally:
    time.sleep(2)
    driver.quit()

