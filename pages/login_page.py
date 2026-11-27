from base.page_base import BasePage
from selenium.webdriver.common.by import By
from config import BASE_URL
class PageLogin(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.username=By.ID,'user-name'
        self.password=By.ID,'password'
        self.login_button=By.ID,'login-button'

        self.fail_result=By.XPATH,'//*[@id="login_button_container"]/div/form/div[3]/h3'

    def get_login_page(self):
        self.driver.get(BASE_URL)

    def login(self,username,password):
        self.base_input(self.username,username)
        self.base_input(self.password,password)
        self.base_click(self.login_button)

    def get_success_result(self):
        return self.driver.current_url

    def get_fail_result(self):
            return self.fd_element(self.fail_result).text
    