from pages.login_page import PageLogin
import pytest
from base import logger
from tools import read_json

class TestLogin:

    @pytest.mark.parametrize('username,password,expect',read_json('success_login_data.json'))
    def test_login_success(self,pre_login,username,password,expect):
        pre_login.login(username,password)
        result=pre_login.get_success_result()
        logger.info(f'登录的结果为：{result}')
        assert expect in result

    @pytest.mark.parametrize('username,password,expect',read_json('fail_login_data.json'))
    def test_login_fail(self,pre_login,username,password,expect):
            pre_login.login(username,password)
            result=pre_login.get_fail_result()
            logger.info(f'登录的结果为：{result}')
            assert expect in result
        