from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time

class PageComplete(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.home_btn=By.ID,'back-to-products'
        self.home_sign=By.CLASS_NAME,'title'

        self.pdf_gen_btn=By.ID,'generate-pdf-order'

    def back_to_home(self):
        self.base_click(self.home_btn)
        #Product
        return self.fd_element(self.home_sign).text
