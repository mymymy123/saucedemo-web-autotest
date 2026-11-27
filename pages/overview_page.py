from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time


class PageOverview(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.cancel_btn=By.ID,'cancel'
        self.cancel_sign=By.CLASS_NAME,'title'

        self.finsh_btn=By.ID,'finish'
        self.finsh_sign=By.CLASS_NAME,'title'

        self.cart_items=By.XPATH,'//*[@class="cart_item"]'
        self.cart_badge=By.CLASS_NAME,'shopping_cart_badge'


    def check_item_equal(self):
        #默认以全部商品进行结算
        checkout_num=len(self.fd_elements(self.cart_items))
        cart_num=int(self.fd_element(self.cart_badge).text)
        return checkout_num==cart_num

    def finsh_checkout(self):
        self.base_click(self.finsh_btn)
        #Checkout: Complete!
        return self.fd_element(self.finsh_sign).text

    def cancel_checkout(self):
        self.base_click(self.cancel_btn)
        #Product
        return self.fd_element(self.cancel_sign).text       