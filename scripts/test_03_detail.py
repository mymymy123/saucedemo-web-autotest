from pages.detail_page import PageDetail
import pytest
from base import logger
from tools import read_json

class TestDetail:

    def test_01_back_list(self,pre_detail):
        result=pre_detail.back_to_products()
        logger.info(f'返回结果为：{result}')
        assert 'Product' in result

    def test_02_enter_cart(self,pre_detail):
        result=pre_detail.enter_cart()
        logger.info(f'进入购物车结果为：{result}')
        assert 'Cart' in result

    def test_03_add_cart(self,pre_detail):
        origin_cart_num=pre_detail.get_cart_badge()
        result=pre_detail.add_cart()
        logger.info(f'添加结果为：{result}')
        assert result==origin_cart_num+1

    def test_04_remove_cart(self,pre_detail):
        pre_detail.add_cart()
        origin_cart_num=pre_detail.get_cart_badge()
        result=pre_detail.remove_cart()
        logger.info(f'删除结果为：{result}')
        assert result==origin_cart_num-1

