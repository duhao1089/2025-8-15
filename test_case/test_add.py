from datetime import datetime

import allure
import pytest
from selenium import webdriver
from time import sleep
from Page.LoginPage import LoginPage
from Page.AddPage import AddPage

@allure.feature("航班管理模块")
class TestFlightManage():
    @allure.story("航班添加场景")
    @allure.title("添加航班")

    def test_web_add_local_flight(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            add = AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击航班管理"):
            add.cl_hangban()
        with allure.step("添加国内航班"):
            add.cl_addgl()
        with allure.step("输入航班号"):
            add.set_hbh("GH1234")
        with allure.step("出发机场"):
            add.cl_cfjc()
        with allure.step("到达机场"):
            add.cl_ddjc()
        with allure.step("出发时间"):
            add.set_cfsj("0020260101")
        with allure.step("到达时间"):
            add.set_ddsj("0020260102")
        with allure.step("确定"):
            add.cl_but()
        with allure.step("断言"):
            assert add.get_text() == "航班新增成功！"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

    def test_web_add_international_flight(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            add = AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击航班管理"):
            add.cl_hangban()
        with allure.step("添加国际航班"):
            add.cl_addgw()
        with allure.step("输入航班号"):
            add.set_hbh2("GH1234")
        with allure.step("出发机场"):
            add.cl_cfjc2()
        with allure.step("到达机场"):
            add.cl_ddjc2()
        with allure.step("出发时间"):
            add.set_cfsj2("0020260101")
        with allure.step("到达时间"):
            add.set_ddsj2("0020260102")
        with allure.step("确定"):
            add.cl_but2()
        with allure.step("断言"):
            assert add.get_text() == "航班新增成功！"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

    def test_web_edit_flight_datetime(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            add = AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("点击航班管理"):
            add.cl_hangban()
        with allure.step("点击编辑"):
            add.cl_bj()
        with allure.step("修改出发时间"):
            add.set_cfrq("00202601011111")
        with allure.step("修改到达时间"):
            add.set_cfrq("00202601021222")
        with allure.step("断言"):
            assert add.get_text() == "航班修改成功！"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()
