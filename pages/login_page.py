from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    # Locators
    username = (By.NAME, "username")
    password = (By.NAME, "password")
    login_btn = (By.XPATH, "//input[@value='Log In']")
    logout_link = (By.LINK_TEXT, "Log Out")
    error_msg = (By.XPATH, "//p[@class='error']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, user, pwd):
        self.enter_text(self.username, user)
        self.enter_text(self.password, pwd)
        self.click(self.login_btn)

    def is_logged_in(self):
        return self.is_visible(self.logout_link)

    def get_error_message(self):
        if self.is_visible(self.error_msg):
            return self.get_text(self.error_msg)
        return None
