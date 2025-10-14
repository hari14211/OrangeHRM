import pytest
import time


from Config.config import TestData
from Pages.LoginPage import LoginPage
from Tests.Test_Base  import Test_Base


class Test_LoginPage(Test_Base):
    def test_do_login(self):

        login_page = LoginPage(self.driver)
        login_page.do_login(TestData.Username, TestData.Password)
