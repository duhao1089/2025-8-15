import pytest
import os

if __name__ == '__main__':
    pytest.main(["-sq",'./test_case',"--clean-alluredir","-alluredir=./allure/tmp"])
    os.system("allure generatr ./allure/tmp -o ./allure/report-c")