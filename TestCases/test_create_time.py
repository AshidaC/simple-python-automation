import json

import pytest

from PageObjects.LoginPage import LoginPage
from Utilities.BaseClass import BaseClass
from TestData.HomePageData import HomePageData


class TestCreateTime(BaseClass):
    def test_create_time(self, getData):
        test_data = json.loads(f'{getData["test_data"]}')
        print(json.loads(f'{getData["test_data"]}'))
        loginPage = LoginPage(self.driver)
        homePage = loginPage.login(getData["aura_username"], getData["aura_password"])
        timeManagement = homePage.navigateToModule(test_data["module"], test_data["submodule"], test_data["section"])
        timeManagement.createTimeEntry(
             test_data['project_type'], test_data['project_s'], test_data['entry_date'], test_data['start_time'],
             test_data['end_time'],
             test_data['Comment_s'])
        # print(json.loads(f'{getData["test_data"]}'))
        # test_data = json.loads(f'{getData["test_data"]}')
        # print(test_data['start_time'])

    @pytest.fixture(params=HomePageData.getTestData("CreateTime"))
    def getData(self, request):
        return request.param
