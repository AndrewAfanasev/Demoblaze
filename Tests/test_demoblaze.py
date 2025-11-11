import pytest
# from selenium import webdriver
# from webdriver_manager.firefox import GeckoDriverManager
# from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@pytest.fixture
def wait(browser):
    return WebDriverWait(browser, 10)

@pytest.fixture
def browser():
    #browser = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service as ChromeService
    from webdriver_manager.chrome import ChromeDriverManager

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

class TestDemoblaze:
    def test_demoblaze(self, browser, wait):

        # 1. Открыть сайт
        browser.get("https://www.demoblaze.com/")

        # 2. Авторизация
        login_button = wait.until(EC.element_to_be_clickable((By.ID, "login2")))
        login_button.click()

        username_field = wait.until(EC.visibility_of_element_located((By.ID, "loginusername")))
        password_field = browser.find_element(By.ID, "loginpassword")

        username_field.clear()
        username_field.send_keys("Валера")
        password_field.clear()
        password_field.send_keys("Валера")

        login_submit = browser.find_element(By.XPATH, "//button[contains(text(), 'Log in')]")
        login_submit.click()
        time.sleep(2)

        # 3. Переход на вкладку Laptops
        laptops_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Laptops")))
        laptops_link.click()

        # 4. Добавить MacBook Pro в корзину
        macbook_pro_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "MacBook Pro")))
        macbook_pro_link.click()

        add_to_cart_button = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Add to cart")))
        add_to_cart_button.click()




