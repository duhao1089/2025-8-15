from selenium import webdriver
from time import sleep

from selenium.webdriver.common.by import By

from Page.BasePage import BasePage
jccs=(By.XPATH,'/html/body/div/div/div[1]/div/div[2]/a[3]')
xzw=(By.XPATH, '//*[@id="newSeatNumber"]')
zjhb=(By.XPATH, '//*[@id="transferFlightNumber"]')
but1=(By.XPATH,'//*[@id="seatEditTestForm"]/button')
but2=(By.XPATH,'//*[@id="transferTestForm"]/button')

dy_xzw=(By.XPATH,'//*[@id="testResults"]/div[92]')
dy_xzw2=(By.XPATH,'//*[@id="testResults"]/div[99]')
dy_xzw3=(By.XPATH,'//*[@id="testResults"]/div[18]')

dy_zjhb=(By.XPATH,'//*[@id="testResults"]/div[24]')
dy_zjhb2=(By.XPATH,'//*[@id="testResults"]/div[27]')
dy_zjhb3=(By.XPATH,'//*[@id="testResults"]/div[30]')



class ModifyPage(BasePage):
    def jccs(self):
        self.cl_el(jccs)
    def set_xzw(self,value):
        self.set_el(xzw,value)

    def set_zjhb(self,value):
        self.set_el(zjhb,value)

    def but1(self):
        self.cl_el(but1)

    def but2(self):
        self.cl_el(but2)
    def dy_xzw(self):
        self.dy_el(dy_xzw)

    def dy_xzw2(self):
        self.dy_el(dy_xzw2)
    def ass_text(self,shuzi):
        if shuzi==1:
            return self.dy_el(dy_xzw)
        elif shuzi==2:
            return self.dy_el(dy_xzw2)
        else:
            return self.dy_el(dy_xzw3)

    def ass_text2(self,shuzi):
        if shuzi==1:
            return self.dy_el(dy_zjhb)
        elif shuzi==2:
            return self.dy_el(dy_zjhb2)
        else:
            return self.dy_el(dy_zjhb3)
