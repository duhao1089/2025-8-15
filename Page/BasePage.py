from  selenium import webdriver

from time import sleep

class BasePage:
    def __init__(self,driver):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost:8080/login-fixed.html")
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

    def cl_el (self,path):
        self.driver.find_element(*path).click()

    def set_el (self,path,value):
        self.driver.find_element(*path).clear()
        self.driver.find_element(*path).send_keys(value)

    def dy_el (self,path):
        return self.driver.find_element(*path).text

    def get_text (self):
        return self.driver.switch_to.alert.text

    def return_el(self,path):
        return self.driver.find_element(*path)
