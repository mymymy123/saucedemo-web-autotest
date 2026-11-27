import pytest
from base import logger
from tools import read_json


class TestOverview:

    def test_01_finsh_checkout(self,pre_overview):
        result=pre_overview.finsh_checkout()
        logger.info(f'继续结算结果：{result}')
        assert 'Checkout: Complete' in result

    def test_02_cancel_checkout(self,pre_overview):
        result=pre_overview.cancel_checkout()
        logger.info(f'取消结算结果：{result}')
        assert 'Product' in result
