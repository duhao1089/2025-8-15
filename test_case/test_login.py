from datetime import datetime

import allure
import pytest
from selenium import webdriver
from time import sleep
from Page.LoginPage import LoginPage

@allure.feature("登录模块")
class TestUserLogin():
    @allure.story("登录场景")
    @allure.title("多账户登录")
    @pytest.mark.parametrize("user,pas,ass",[
        ("admin","123456","功能菜单"),
        ("user1","123456","功能菜单"),
        ("user2","abcdef","功能菜单")])

    def test_web_user_login(self,user,pas,ass):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
        with allure.step("输入用户名"):
            login.set_name(user)
        with allure.step("输入密码"):
            login.set_pas(pas)
        with allure.step("点击登录"):
            login.cl_but()
        sleep(2)
        with allure.step("断言"):
            assert login.dy_ass() == ass
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:S'), allure.attachment_type.PNG)
        driver.quit()

