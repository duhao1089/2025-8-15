from datetime import datetime

import allure
import pytest
from selenium import webdriver
from time import sleep
from Page.LoginPage import LoginPage
from Page.ModifyPage import ModifyPage

@allure.feature("集成测试模块")
class TestSystemIntegration():
    @allure.story("申请登机牌后修改座位信息场景")
    @allure.title("申请登机牌后修改座位信息")
    @pytest.mark.parametrize("djph,zwh,ass",[("BP8001", "32A", "座位修改成功,nub"),
        ("BP8002", "16B", "座位修改成功",1),
        ("BP8003", "32Z", "不存在或不可用",2),
        ("BP8004", "55D", "座位修改成功",1),
        ("BP8005", "", "座位号不能为空",3)])


    def test_web_integration_boarding_pass_apply_and_edit(self,djph,zwh,ass,nub):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            mod=ModifyPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击集成测试模块"):
            mod.jccs()
        with allure.step("输入新座位号"):
            mod.dy_xzw()
        with allure.step("点击执行"):
            mod.but1()
        with allure.step("断言"):
            assert mod.ass_text(nub) == ass
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

    @allure.story("集成测试场景")
    @allure.title("申请行李牌后添加转机信息")
    @pytest.mark.parametrize("xlp,zjhb ,ass,nub ", [
        ("LP5001", "CX345", "添加成功",1),
        ("LP5002", "CX9999999", "不存在或不可用",2),
        ("LP5003", "ES101", "添加成功",1),
        ("LP5004", "", "转机航班号不能为空",3)
    ])
    def test_web_integration_luggage_pass_add_transfer(self,xlp,zjhb,ass,nub):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            mod=ModifyPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击集成测试模块"):
            mod.jccs()
        with allure.step("输入新座位号"):
            mod.dy_xzw()
        with allure.step("点击执行"):
            mod.but1()
        with allure.step("断言"):
            assert mod.ass_text2(nub) == ass
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

