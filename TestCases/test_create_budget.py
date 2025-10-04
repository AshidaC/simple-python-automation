import json

import pytest

from PageObjects.LoginPage import LoginPage
from Utilities.BaseClass import BaseClass
from TestData.HomePageData import HomePageData


class TestCreateBudget(BaseClass):
    def test_create_budget(self, getData):
        test_data = json.loads(f'{getData["test_data"]}')
        print(json.loads(f'{getData["test_data"]}'))
        loginPage = LoginPage(self.driver)
        homePage = loginPage.login(getData["aura_username"], getData["aura_password"])
        budgetManagement = homePage.navigateToModule(test_data["module"], test_data["submodule"], test_data["section"])
        budgetManagement.createBudgetEntry(
            test_data['activity_s'], test_data['category_s'], test_data['sub_category'], test_data['amount_s'],
            test_data['date_s'], test_data['approver_s'], test_data['entity_s'], test_data['reference_s'],
            test_data['expense_for'], test_data['expense_module'],
            test_data['expense_details'], test_data['browse_file'])
        budgetManagement.validateBudgetEntry(
            test_data['activity_s'], test_data['category_s'], test_data['sub_category'], test_data['amount_s'],
            test_data['date_s'], test_data['approver_s'], test_data['entity_s'], test_data['reference_s'],
            test_data['expense_for'], test_data['expense_module'],
            test_data['expense_details'])

    @pytest.fixture(params=HomePageData.getTestData("CreateBudget"))
    def getData(self, request):
        return request.param
