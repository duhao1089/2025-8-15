from selenium import webdriver
from time import sleep
import select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Page.BasePage import BasePage


hangban=(By.XPATH, '/html/body/div/div/div[1]/div/div[2]/a[1]')
addgl=(By.XPATH,'/html/body/div[1]/div/div/div/div[1]/div/button[1]')
hbh=(By.XPATH,'//*[@id="flightNumber"]')
jx=(By.ID,'aircraft')
cfjc = (By.ID, 'departureAirport')
ddjc = (By.ID, 'arrivalAirport')

cfsj=(By.XPATH,'//*[@id="departureTime"]')
ddsj=(By.XPATH,'//*[@id="arrivalTime"]')
but=(By.XPATH,'//*[@id="addFlightModal"]/div/div/div[3]/button[2]')


addgw=(By.XPATH,'/html/body/div[1]/div/div/div/div[1]/div/button[2]')
hbh2=(By.XPATH,'//*[@id="intlFlightNumber"]')
jx2=(By.ID,'intlAircraft')
cfjc2 = (By.ID, 'intlDepartureAirport')
ddjc2 = (By.ID, 'intlArrivalAirport')


cfsj2=(By.XPATH,'//*[@id="intlDepartureTime"]')
ddsj2=(By.XPATH,'//*[@id="intlArrivalTime"]')
but2=(By.XPATH,'//*[@id="addIntlFlightModal"]/div/div/div[3]/button[2]')



bj=(By.XPATH,'//*[@id="flightTableBody"]/tr[1]/td[9]/button')
cfrq=(By.ID,'editDepartureTime')
ddrq=(By.ID,'editArrivalTime')

class AddPage(BasePage):
    #修改信息
    def cl_bj(self):
        self.cl_el(bj)
    def set_cfrq(self,value):
        self.set_el(cfrq,value)
    def set_ddrq(self,value):
        self.set_el(ddrq,value)


    def cl_hangban(self):
        self.cl_el(hangban)
    def cl_addgl(self):
        self.cl_el(addgl)
    def set_hbh(self,value):
        self.set_el(hbh,value)
    def cl_jx(self):
        self.cl_el(jx)
    def cl_cfjc(self):
        self.cl_el(cfjc)
    def cl_ddjc(self):
        self.cl_el(ddjc)
    def set_cfsj(self,value):
        self.set_el(cfsj,value)
    def set_ddsj(self,value):
        self.set_el(ddsj,value)
    def cl_but(self):
        self.cl_el(but)

    def cl_addgw(self):
        self.cl_el(addgw)
    def set_hbh2(self,value):
        self.set_el(hbh2,value)
    def cl_jx2(self):
        self.cl_el(jx2)
    def cl_cfjc2(self):
        self.cl_el(cfjc2)
    def cl_ddjc2(self):
        self.cl_el(ddjc2)
    def set_cfsj2(self,value):
        self.set_el(cfsj2,value)
    def set_ddsj2(self,value):
        self.set_el(ddsj2,value)
    def cl_but2(self):
        self.cl_el(but)

    def select1(self,index):
        select = Select(self.return_el(jx))
        select.select_by_index(index)
    def select2(self,index):
        select = Select(self.return_el(cfjc))
        select.select_by_index(index)
    def select3(self,index):
        select = Select(self.return_el(cfjc))
        select.select_by_index(index)

    def select7(self,index):
        select = Select(self.return_el(jx2))
        select.select_by_index(index)
    def select8(self,index):
        select = Select(self.return_el(cfjc2))
        select.select_by_index(index)
    def select9(self,index):
        select = Select(self.return_el(cfjc2))
        select.select_by_index(index)


