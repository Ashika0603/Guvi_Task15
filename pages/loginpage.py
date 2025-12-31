from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    #locators
    username = (By.NAME, "username")
    password = (By.NAME, "password")
    login_button = (By.XPATH, "//button[@type='submit']")
    dashboard = (By.XPATH, "//h6[text()='Dashboard']")

    def login(self, user, pwd):
        #explicit wait - waiting until username is located and send username
        self.wait.until(EC.visibility_of_element_located(self.username)).send_keys(user)
        #send password value
        self.driver.find_element(*self.password).send_keys(pwd)
        #button click
        self.driver.find_element(*self.login_button).click()

    def successful_login(self):
        try:
            #explicit wait - waiting until locating dashboard text
            self.wait.until(EC.visibility_of_element_located(self.dashboard))
            return True
        except:
            return False

