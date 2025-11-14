class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        self.driver.find_element(*locator).click()

    def enter_text(self, locator, text):
        self.driver.find_element(*locator).send_keys(text)

    def is_visible(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except:
            return False

    def get_text(self, locator):
        return self.driver.find_element(*locator).text
