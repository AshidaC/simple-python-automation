import json

import pytest

from PageObjects.LoginPage import LoginPage
from Utilities.BaseClass import BaseClass
from TestData.HomePageData import HomePageData


class TestEditTime(BaseClass):
    def test_edit_time(self, getData):
        test_data = json.loads(f'{getData["test_data"]}')
        print(json.loads(f'{getData["test_data"]}'))
        loginPage = LoginPage(self.driver)
        homePage = loginPage.login(getData["aura_username"], getData["aura_password"])
        timeManagement = homePage.navigateToModule(test_data["module"], test_data["submodule"], test_data["section"])
        # timeManagement.editTimeEntry(test_data['end_time1'])
        timeManagement.getTimeEntry()

    @pytest.fixture(params=HomePageData.getTestData("EditTime"))
    def getData(self, request):
        return request.param

