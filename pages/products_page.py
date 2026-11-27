from base.page_base import BasePage
from selenium.webdriver.common.by import By
import time

class PageProducts(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.side_bar=By.ID,'react-burger-menu-btn'
        self.reset_btn=By.ID,'reset_sidebar_link'

        self.logout_btn=By.ID,'logout_sidebar_link'

        self.cart_btn=By.CLASS_NAME,'shopping_cart_link'
        self.cart_sign=By.CLASS_NAME,'title'

        self.login_button=By.ID,'login-button'

        self.first_product_add=By.XPATH,'//*[@class="inventory_item"][1]//button'

        self.first_product_remove=By.XPATH,'//*[contains(@class,"btn_secondary")][1]'

        self.first_product_img=By.XPATH,'//*[@class="inventory_item"][1]//div[@class="inventory_item_img"]'
        self.first_product_title=By.XPATH,'//*[@class="inventory_item"][1]//div[@class="inventory_item_name "]'

        self.sort_option=By.CLASS_NAME,'product_sort_container'



    def reset(self):
        self.base_click(self.side_bar)
        self.base_click(self.reset_btn)
        self.driver.refresh()

    def logout(self):
        self.base_click(self.side_bar)
        self.base_click(self.logout_btn)
        return self.is_element_exist(self.login_button)

    def enter_cart(self):
        self.base_click(self.cart_btn)
        return self.fd_element(self.cart_sign).text

    def add_cart(self):
        self.base_click(self.first_product_add)
        return self.fd_element(self.first_product_add).text

    def remove_cart(self):
        self.base_click(self.first_product_add)
        time.sleep(1)
        self.base_click(self.first_product_remove)
        return self.fd_element(self.first_product_remove).text


    def goto_detail(self,method):
        if method=='img':
            self.base_click(self.first_product_img)
        elif method=='title':
            self.base_click(self.first_product_title)
        return self.driver.current_url

    def change_sort(self,method):
        self.base_select_list(self.sort_option,method)
        return self.fd_element(self.first_product_title).text