# Sauce Demo Web UI 自动化测试项目

## 📖 项目简介

本项目是基于 Python + Selenium + Pytest 搭建的 Web UI 自动化测试框架。选择 **Sauce Demo（Swag Labs）** 作为被测系统，涵盖了用户登录、商品浏览、购物车管理、订单结算等完整电商业务流程。

项目采用 **POM (Page Object Model)** 设计模式，实现了数据驱动和测试报告的生成，适合作为自动化测试学习与实战落地的参考。

## 🛠️ 技术栈

| 类别 | 技术 |
| :--- | :--- |
| **编程语言** | Python |
| **自动化工具** | Selenium |
| **测试框架** | Pytest |
| **设计模式** | POM (页面对象模型) |
| **报告生成** | Allure Report |
| **其他** | JSON (数据驱动)、Logging (日志记录) |

## 📁 目录结构

```text
├── base/                # 基础层，封装底层操作 (如 WebDriver 实例化、通用等待等)
│   └── page_base.py     # 页面基类，提供公共方法
├── data/                # 测试数据层 (存放测试账号、结算信息等)
├── log/                 # 运行日志目录
├── pages/               # 页面对象层 (POM)，将页面元素与业务逻辑分离
│   ├── cart_page.py         # 购物车页
│   ├── complete_page.py     # 订单完成页
│   ├── detail_page.py       # 商品详情页
│   ├── Info_page.py         # 结算信息填写页
│   ├── login_page.py        # 登录页
│   ├── overview_page.py     # 订单核对页
│   └── products_page.py     # 商品列表页
├── report/              # 测试报告存放目录 (Allure)
├── scripts/             # 测试用例层 (测试脚本)
│   ├── test_01_login.py     # 登录模块测试
│   ├── test_02_products.py  # 商品浏览测试
│   ├── test_03_detail.py    # 详情页测试
│   ├── test_04_cart.py      # 购物车测试
│   ├── test_05_checkoutInfo.py # 结算信息填写测试
│   ├── test_06_overview.py  # 订单核对测试
│   └── test_07_complete.py  # 订单完成测试
├── config.py            # 全局配置文件 (如 URL、超时时间等)
├── conftest.py          # Pytest 共享夹具 (Fixture) 配置
├── pytest.ini           # Pytest 运行参数配置
├── tools.py             # 通用工具类
└── .gitignore           # Git 忽略文件配置
```
