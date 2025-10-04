import pytest

from PageObjects.LoginPage import LoginPage
from Utilities.BaseClass import BaseClass
from TestData.HomePageData import HomePageData


class TestLogin(BaseClass):
    def test_login(self, getData):
        loginPage = LoginPage(self.driver)
        homePage = loginPage.login(getData["aura_username"], getData["aura_password"])
        # homePage.navigateToModule(getData["module"], getData["submodule"], getData["section"])
        tm = homePage.navigateToModule(getData["module"], getData["submodule"], getData["section"])
        tm.mySelf()

        # todo : to log out of home page.

    @pytest.fixture(params=HomePageData.getTestData("CreateBudget"))
    def getData(self, request):
        return request.param
