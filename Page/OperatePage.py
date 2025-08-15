from selenium import webdriver
from time import sleep
import select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Page.BasePage import BasePage
#申请登机牌
djp=(By.XPATH,'/html/body/div/div/div[1]/div/div[2]/a[2]')
djpgl=(By.XPATH,'/html/body/div[1]/div/div/div/div[1]/div/button')
name=(By.XPATH,'//*[@id="passengerName"]')
hunmber=(By.XPATH,'//*[@id="flightNumber"]')
seat=(By.XPATH,'//*[@id="seatNumber"]')
entrance=(By.XPATH,'//*[@id="gate"]')
number=(By.XPATH,'//*[@id="luggageTag"]')
time=(By.XPATH,'//*[@id="boardingTime"]')
but=(By.XPATH,'//*[@id="applyBoardingPassModal"]/div/div/div[3]/button[2]')
#取消登机牌
quxiao=(By.XPATH,'//*[@id="boardingPassTableBody"]/tr[4]/td[9]/button')

class Operate(BasePage):
    #申请登机牌
    def cl_djp(self):
        self.cl_el(djp)
    def cl_djpgl(self):
        self.cl_el(djpgl)
    def set_name(self,value):
        self.set_el(name,value)
    def hnumber(self,index):
        select = Select(self.return_el(hunmber))
        select.select_by_index(index)
    def set_seat(self,value):
        self.set_el(seat,value)
    def set_entrance(self,value):
        self.set_el(entrance,value)
    def number(self,index):
        select = Select(self.return_el(hunmber))
        select.select_by_index(index)
    def time(self,value):
        self.set_el(time, value)
    def but(self):
        self.cl_el(but)

    #取消登机牌
    def cl_quxiao(self):
        self.cl_el(quxiao)

