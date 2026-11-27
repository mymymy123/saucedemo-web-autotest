from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time

class PageCheckoutInfo(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.first_name=By.ID,'first-name'
        self.last_name=By.ID,'last-name'
        self.zip=By.ID,'postal-code'

        self.cancel_btn=By.ID,'cancel'
        self.cart_sign=By.CLASS_NAME,'title'

        self.continue_btn=By.ID,'continue'
        self.next_sign=By.CLASS_NAME,'title'
        
        self.alert=By.CLASS_NAME,'error-button'
        self.error_hint=By.XPATH,'//*[@role="alert"]'


    def back_to_cart(self):
        self.base_click(self.cancel_btn)
        #cart
        return self.fd_element(self.cart_sign).text

    def fill_info(self,first_name,last_name,zip):
        self.base_input(self.first_name,first_name)
        self.base_input(self.last_name,last_name)
        self.base_input(self.zip,zip)

    def next_step(self):
        self.base_click(self.continue_btn)
        
        if self.is_element_exist(self.alert):
            return self.fd_element(self.error_hint).text
        #Checkout: Overview
        return self.fd_element(self.next_sign).text

        
