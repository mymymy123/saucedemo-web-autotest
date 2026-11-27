from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time

class PageDetail(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.add=By.ID,'add-to-cart'

        self.remove=By.ID,'remove'

        self.back_products=By.ID,'back-to-products'
        self.products_sign=By.CLASS_NAME,'title'

        self.cart_btn=By.CLASS_NAME,'shopping_cart_link'
        self.cart_sign=By.CLASS_NAME,'title'
        self.cart_badge=None

    def get_cart_badge(self):
        if self.cart_badge:
            return int(self.fd_element(self.cart_badge).text)
        return 0

    def enter_cart(self):
        self.base_click(self.cart_btn)
        return self.fd_element(self.cart_sign).text

    def add_cart(self):
        self.base_click(self.add)
        self.cart_badge=By.CLASS_NAME,'shopping_cart_badge'
        return self.get_cart_badge()

    def remove_cart(self):
        if not self.get_cart_badge()-1:
            self.cart_badge=None
            
        self.base_click(self.remove)
        return self.get_cart_badge()

    def back_to_products(self):
        self.base_click(self.back_products)
        return self.fd_element(self.products_sign).text
