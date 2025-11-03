from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time

# === 1. Chrome Options ===
options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-setuid-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--disable-features=NetworkService")
options.add_argument("--start-maximized")

# === 3. Initialize WebDriver ===
service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.set_page_load_timeout(180)
wait = WebDriverWait(driver, 15)

try:
    # === 4. Open target page ===
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)

    # --- BASIC FIELD (By ID) ---
    first_name = wait.until(EC.presence_of_element_located((By.ID, "firstName")))
    first_name.send_keys("Shrinidhi")

    # --- 1️⃣ Nested CSS selector ---
    # div wrapper > input child
    last_name = driver.find_element(
        By.CSS_SELECTOR, "div#userName-wrapper > div input[id='lastName']"
    )
    last_name.send_keys("Upadhyaya")

    # --- 2️⃣ Attribute-based CSS selector ---
    email = driver.find_element(By.CSS_SELECTOR, "input[placeholder='name@example.com']")
    email.send_keys("shrini.devops@gmail.com")

    # --- 3️⃣ Text-based XPath ---
    gender_label = driver.find_element(By.XPATH, "//label[text()='Male']")
    gender_label.click()

    # --- 4️⃣ Logical OR XPath ---
    mobile = driver.find_element(
        By.XPATH,
        "//input[@id='userNumber' or @placeholder='Mobile Number']",
    )
    mobile.send_keys("7204200386")

    # --- 5️⃣ Position-based XPath (first textarea) ---
    address = driver.find_element(By.XPATH, "(//textarea[@id='currentAddress'])[1]")
    address.send_keys("Sahyadri College of Engineering & Management, Mangaluru")

    # === 6. Scroll and click submit via JS ===
    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", submit_btn)

    # === 7. Print confirmation modal ===
    modal = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "modal-content")))
    print("\n=== ✅ ADVANCED LOCATOR FORM SUBMITTED ===")
    print(modal.text)

except Exception as e:
    print("\n⚠️  Error:", e)

finally:
    time.sleep(2)
    driver.quit()

