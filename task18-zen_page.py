from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ZenPage(BasePage):
    # Locators
    USERNAME_BOX = (By.ID, "username")
    PASSWORD_BOX = (By.ID, "password")
    SUBMIT_BTN = (By.ID, "login-btn")
    LOGOUT_BTN = (By.XPATH, "//button[text()='Logout']")

    def enter_credentials(self, username, password):
        self.driver.find_element(*self.USERNAME_BOX).send_keys(username)
        self.driver.find_element(*self.PASSWORD_BOX).send_keys(password)

    def click_login(self):
        self.click(self.SUBMIT_BTN)

    def is_input_box_displayed(self):
        return self.driver.find_element(*self.USERNAME_BOX).is_displayed()