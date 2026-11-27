import pytest
from base import logger
from tools import read_json


class TestCheckInfo:

    def test_01_cancel_checkout(self,pre_checkoutInfo):
        result=pre_checkoutInfo.back_to_cart()
        logger.info(f'取消结果为：{result}')
        assert 'Cart' in result

    @pytest.mark.parametrize('first_name,last_name,zip,expect',read_json('info_data.json'))
    def test_02_continue_checkout(self,pre_checkoutInfo,first_name,last_name,zip,expect):
        pre_checkoutInfo.fill_info(first_name,last_name,zip)
        result=pre_checkoutInfo.next_step()
        logger.info(f'继续结算结果为：{result}')
        assert  result == expect


