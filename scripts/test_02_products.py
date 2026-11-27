from pages.products_page import PageProducts
import pytest
from base import logger
from tools import read_json

class TestProducts:

    def test_01_add_cart(self,pre_home):
        result=pre_home.add_cart()
        logger.info(f'添加结果为：{result}')
        assert 'Remove' in result

    def test_02_remove_cart(self,pre_home):
        result=pre_home.remove_cart()
        logger.info(f'删除结果为：{result}')
        assert 'Add' in result

    @pytest.mark.parametrize('method',['img', 'title'])
    def test_03_detail(self,pre_home,method):
        result=pre_home.goto_detail(method)
        logger.info(f'进入详情结果为：{result}')
        assert 'inventory-item.html' in result

    def test_04_logout(self,pre_home):
        result=pre_home.logout()
        logger.info(f'退出结果为：{result}')
        assert result ==True

    def test_05_enter_cart(self,pre_home):
        result=pre_home.enter_cart()
        logger.info(f'进入购物车结果为：{result}')
        assert 'Cart' in result

    @pytest.mark.parametrize('method,expect',read_json('sort_option.json'))
    def test_06_sort_item(self,pre_home,method,expect):
        result=pre_home.change_sort(method)
        logger.info(f'进入购物车结果为：{result}')
        assert expect == result


        

