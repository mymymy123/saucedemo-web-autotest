from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time

class PageCart(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.back_products=By.ID,'continue-shopping'
        self.products_sign=By.CLASS_NAME,'title'

        self.checkout_btn=By.ID,'checkout'
        self.checkout_sign=By.CLASS_NAME,'title'

        self.cart_list=By.XPATH,'//div[@class="cart_item"]'

        self.remove_btn=By.XPATH,'//div[@class="cart_item"]//button[text()="Remove"]'

    def get_cart_list(self):
        if self.is_element_exist(self.cart_list):
            self.item_list=self.fd_elements(self.cart_list)
            return len(self.item_list)
        return 0

    def remove_item(self,start=0,end=1):
        for item in self.item_list[start:end]:
            item.find_element(by=By.XPATH,value='.//button[text()="Remove"]').click()
        return self.get_cart_list()

    def back_to_products(self):
        self.base_click(self.back_products)
        return self.fd_element(self.products_sign).text

    def go_checkout(self):
        self.base_click(self.checkout_btn)
        return self.fd_element(self.checkout_sign).text
        
    