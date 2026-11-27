import pytest
from tools import DriverTools,read_json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.login_page import PageLogin
from pages.products_page import PageProducts
from pages.detail_page import PageDetail
from pages.cart_page import PageCart
from pages.Info_page import PageCheckoutInfo
from pages.overview_page import PageOverview
from pages.complete_page import PageComplete
import time

@pytest.fixture()
def browser():
    path =r"C:\Users\豆浆\AppData\Local\Google\Chrome\Application\chromedriver.exe"  # 定义驱动路径
    ser = Service(executable_path=path)  # 实例化Chrome浏览器服务驱动
    driver = webdriver.Chrome(service=ser)  # 打开Chrome浏览器
    # 设置浏览器最大化
    driver.maximize_window()
    driver.implicitly_wait(10)  # 全局隐式等待
    # 返回浏览器驱动对象
    yield driver
    time.sleep(2)
    driver.quit()

@pytest.fixture()
def pre_login(browser):
    page_login=PageLogin(browser)
    page_login.get_login_page()
    return page_login

@pytest.fixture()
def pre_home(browser,pre_login):
    page_products=PageProducts(browser)
    pre_login.login('standard_user','secret_sauce')
    return page_products


@pytest.fixture()
def pre_detail(browser,pre_home):
    detail_page=PageDetail(browser)
    pre_home.goto_detail(method='title')
    return detail_page


@pytest.fixture()
def pre_cart(browser,pre_home):
    cart_page=PageCart(browser)
    pre_home.add_cart()
    pre_home.enter_cart()
    return cart_page

@pytest.fixture()
def pre_checkoutInfo(browser,pre_cart):
    checkInfo=PageCheckoutInfo(browser)
    pre_cart.go_checkout()
    return checkInfo

@pytest.fixture()
def pre_overview(browser,pre_checkoutInfo):
    overview_page=PageOverview(browser)
    pre_checkoutInfo.fill_info('John','Doe','10001')
    pre_checkoutInfo.next_step()
    return overview_page

@pytest.fixture()
def pre_complete(browser,pre_overview):
    complete_page=PageComplete(browser)
    pre_overview.finsh_checkout()
    return complete_page