from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

from Page.BasePage import BasePage


class LoginPage(BasePage):
    name=(By.XPATH, '//*[@id="username"]')
    pas=(By.XPATH,'//*[@id="password"]')
    but=(By.XPATH,'//*[@id="loginBtn"]')
    ass=(By.XPATH,'/html/body/div/div/div[1]/div/div[1]/h6')


    def set_name(self,name):
        self.set_el(self.name, name)

    def set_pas(self,pas):
        self.set_el(self.pas, pas)

    def cl_but(self):
        self.cl_el(self.but)

    def dy_ass(self):
        return self.dy_el(self.ass)