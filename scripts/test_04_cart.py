from pages.cart_page import PageCart
import pytest
from base import logger
from tools import read_json

class TestCart:

    def test_01_back_list(self,pre_cart):
        result=pre_cart.back_to_products()
        logger.info(f'返回结果为：{result}')
        assert 'Product' in result

    def test_02_go_checkout(self,pre_cart):
        result=pre_cart.go_checkout()
        logger.info(f'进入结算页面结果为：{result}')
        assert 'Checkout: Your Information' == result


    def test_03_remove_item(self,pre_cart):
        origin_num=pre_cart.get_cart_list()
        result=pre_cart.remove_item()
        logger.info(f'移出结果为：{result}')
        assert result==origin_num-1