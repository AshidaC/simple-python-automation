import json

import pytest

from PageObjects.LoginPage import LoginPage
from Utilities.BaseClass import BaseClass
from TestData.HomePageData import HomePageData


class TestDeleteTime(BaseClass):
    def test_delete_budget(self, getData):
        test_data = json.loads(f'{getData["test_data"]}')
        print(json.loads(f'{getData["test_data"]}'))
        loginPage = LoginPage(self.driver)
        homePage = loginPage.login(getData["aura_username"], getData["aura_password"])
        budgetManagement = homePage.navigateToModule(test_data["module"], test_data["submodule"], test_data["section"])
        budgetManagement.deleteBudgetEntry()

    @pytest.fixture(params=HomePageData.getTestData("DeleteBudget"))
    def getData(self, request):
        return request.param