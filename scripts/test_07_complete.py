import pytest
from base import logger
from tools import read_json

class TestComplete:

    def test_01_back_home(self,pre_complete):
        result=pre_complete.back_to_home()
        logger.info(f'返回结果为：{result}')
        assert 'Product' in result