from datetime import datetime

import allure
import pytest
from selenium import webdriver
from time import sleep

from Page.BasePage import BasePage
from Page.LoginPage import LoginPage
from Page.OperatePage import Operate
from Page.AddPage import AddPage

@allure.feature("申请登机牌管理模块")
class TestBoardingPassManage():
    @allure.story("申请登机牌管理模块场景")
    @allure.title("多账户登录")

    def test_web_boarding_pass_apply(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            operate=Operate(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击申请登机牌管理"):
            operate.cl_djpgl()
        with allure.step("点击申请登机牌"):
            operate.cl_djp()
        with allure.step("输入名称"):
            operate.set_name("杜豪")
        with allure.step("选择航班"):
            operate.set_seat("CA1234 (PEK → SHA)")
        with allure.step("输入座位号"):
            operate.set_seat("g2")
        with allure.step("输入座位号"):
            operate.set_seat("g2")
        with allure.step("输入登机牌"):
            operate.set_seat("A12")
        with allure.step("输入登机日期"):
            operate.time("00202601011111")
        with allure.step("输入行李牌"):
            operate.number("00202601011111")
        with allure.step("点击确定"):
            operate.but()
        with allure.step("断言"):
            assert operate.get_text() == "登机牌申请成功！"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

    def test_web_boarding_pass_cancel(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            operate = Operate(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击申请登机牌管理"):
            operate.cl_djpgl()
        with allure.step("点击取消"):
            operate.cl_quxiao()
        with allure.step("断言"):
            assert operate.get_text() == "确定要取消这张登机牌吗？"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'),
                      allure.attachment_type.PNG)
        driver.quit()

