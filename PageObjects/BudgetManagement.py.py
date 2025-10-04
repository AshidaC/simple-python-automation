import time
from datetime import datetime
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select


class BudgetManagement:
    def __init__(self, driver):
        self.driver = driver

    # Create Budget Xpath
    AddBudget = (By.XPATH, "//button[contains(text(),' Add Expense ')]")
    Activity = (By.XPATH, "//input[@formcontrolname='activity']")
    Amount = (By.XPATH, "//input[@name='amount']")
    Date = (By.NAME, "daterangeInput")
    Reference = (By.XPATH, "//input[@formcontrolname='reference']")
    ExpenseDetails = (By.XPATH, "//div[@id='expense_details']/div/p")
    BrowseFile = (By.XPATH, "//input[@formcontrolname='documents']")
    ConfirmButton = (By.XPATH, "//button[contains(text(),'Yes')]")
    # EditDeleteDropdown = (By.XPATH, "//div[@class='d-inline-block pointer option-menu dropdown']")
    # Edit Budget Xpath
    EditDeleteDropdown = (By.XPATH, "//div[@class='d-inline-block pointer option-menu dropdown']")
    EditButton = (By.XPATH, "//div[contains(text(),' Edit')]")
    # Delete Budget Xpath
    DeleteButton = (By.XPATH, "//div[contains(text(),' Delete')]")
    ConfirmDelete = (By.XPATH, "//button[contains(text(),'Delete')]")
    # Browse Activity Xpath
    BrowseActivityButton = (By.XPATH, "//div[contains(text(),' Browse Activity')]")
    ValidateActivity = (By.XPATH, "//label[text()='Activity']/parent::div/following-sibling::div/span")
    ValidateCategory = (By.XPATH, "//label[text()='Category']/parent::div/following-sibling::div/span")
    ValidateSubCategory = (By.XPATH, "//label[text()='Sub Category']/parent::div/following-sibling::div/span")
    ValidateDate = (By.XPATH, "//label[text()='Date']/parent::div/following-sibling::div/span")
    ValidateAmount = (By.XPATH, "//label[text()='Amount']/parent::div/following-sibling::div/span")
    ValidateApprover = (By.XPATH, "//label[text()='Approver']/parent::div/following-sibling::div/span")
    ValidateReference = (By.XPATH, "//label[text()='Reference']/parent::div/following-sibling::div/span")
    ValidateExpenseDetails = (By.XPATH,
                              "//label[text()='Expense Details']/parent::div/following-sibling::div/app-description-show-more/div/span/p")

    # Create Budget Functions
    def getAddBudgetButton(self):
        return self.driver.find_element(*BudgetManagement.AddBudget)

    def getActivity(self):
        return self.driver.find_element(*BudgetManagement.Activity)

    def getCategoryDropdown(self, category):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[0].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{category}')]")

    def getSubCategoryDropdown(self, subcategory):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[1].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{subcategory}')]")

    def getAmount(self):
        return self.driver.find_element(*BudgetManagement.Amount)

    def getDate(self):
        return self.driver.find_element(*BudgetManagement.Date)

    def getApproverDropdown(self, approver):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[2].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{approver}')]")

    def getEntityDropdown(self, entity):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[3].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{entity}')]")

    def getReference(self):
        return self.driver.find_element(*BudgetManagement.Reference)

    def getExpenseForDropdown(self, expensefor):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[4].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{expensefor}')]")

    def getExpenseModuleDropdown(self, expensemodule):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[5].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(
            f"//ul[@class='available-items']/li[contains(text(),'{expensemodule}')]")

    def getExpenseDetails(self):
        return self.driver.find_element(*BudgetManagement.ExpenseDetails)

    def getBrowseFile(self):
        return self.driver.find_element(*BudgetManagement.BrowseFile)

    def getSaveChanges(self):
        return self.driver.find_elements_by_xpath("//button[contains(text(),' Save ')]")[1]

    # Edit Budget Functions
    def getConfirmButton(self):
        return self.driver.find_element(*BudgetManagement.ConfirmButton)

    def getEditDeleteDropdown(self):
        return self.driver.find_elements(*BudgetManagement.EditDeleteDropdown)

    def getEditButton(self):
        return self.driver.find_elements(*BudgetManagement.EditButton)

    # Delete Budget Functions
    def getDeleteButton(self):
        return self.driver.find_elements(*BudgetManagement.DeleteButton)

    def getConfirmDelete(self):
        return self.driver.find_element(*BudgetManagement.ConfirmDelete)

    def getBrowseActivityButton(self):
        return self.driver.find_elements(*BudgetManagement.BrowseActivityButton)

    # Browse Budget Functions
    def getValidateActivity(self):
        return self.driver.find_element(*BudgetManagement.ValidateActivity)

    def getValidateCategory(self):
        return self.driver.find_element(*BudgetManagement.ValidateCategory)

    def getValidateSubCategory(self):
        return self.driver.find_element(*BudgetManagement.ValidateSubCategory)

    def getValidateDate(self):
        return self.driver.find_element(*BudgetManagement.ValidateDate)

    def getValidateAmount(self):
        return self.driver.find_element(*BudgetManagement.ValidateAmount)

    def getValidateApprover(self):
        return self.driver.find_element(*BudgetManagement.ValidateApprover)

    def getValidateReference(self):
        return self.driver.find_element(*BudgetManagement.ValidateReference)

    def getValidateExpenseDetails(self):
        return self.driver.find_element(*BudgetManagement.ValidateExpenseDetails)

    def createBudgetEntry(self, activity, category, subCategory, amount, date, approver, entity, reference, expenseFor,
                          expenseModule, expenseDetails, browseFile):
        time.sleep(5)
        self.getAddBudgetButton().click()
        time.sleep(5)
        self.getActivity().send_keys(activity)
        time.sleep(5)
        self.getCategoryDropdown(category).click()
        time.sleep(5)
        self.getSubCategoryDropdown(subCategory).click()
        time.sleep(5)
        self.getAmount().send_keys(amount)
        time.sleep(5)
        self.getDate().clear()
        time.sleep(5)
        self.getDate().send_keys(date)
        time.sleep(5)
        self.getDate().send_keys(Keys.TAB)
        time.sleep(5)
        self.getApproverDropdown(approver).click()
        time.sleep(5)
        self.getEntityDropdown(entity).click()
        time.sleep(5)
        self.getReference().send_keys(reference)
        time.sleep(5)
        self.getExpenseForDropdown(expenseFor).click()
        time.sleep(5)
        self.getExpenseModuleDropdown(expenseModule).click()
        time.sleep(5)
        self.driver.execute_script("arguments[0].innerText = 'expense details for risk';", self.getExpenseDetails())
        time.sleep(10)
        # self.getExpenseDetails().click()
        # time.sleep(5)
        # self.getExpenseDetails().send_keys(expenseDetails)
        time.sleep(5)
        self.getBrowseFile().send_keys(browseFile)
        time.sleep(5)
        self.getSaveChanges().click()
        time.sleep(10)
        self.getConfirmButton().click()
        time.sleep(5)

    def editBudgetEntry(self, updatedEntity):
        time.sleep(10)
        actions = ActionChains(self.driver)
        actions.move_to_element(self.getEditDeleteDropdown()[5]).perform()

        # actions.move_to_element_with_offset(self.getEditDeleteDropdown()[6],100,-700).perform()
        self.getEditDeleteDropdown()[0].click()
        time.sleep(10)
        rows = self.getEditButton()
        print('lenght:', rows.__len__() - 1)
        print('text:', rows[rows.__len__() - 1].get_attribute('class'))
        time.sleep(5)
        rows[0].click()
        time.sleep(10)
        self.getEntityDropdown(updatedEntity).click()
        time.sleep(5)
        self.getSaveChanges().click()
        time.sleep(10)
        self.getConfirmButton().click()
        time.sleep(5)

    def deleteBudgetEntry(self):
        time.sleep(10)
        actions = ActionChains(self.driver)
        actions.move_to_element(self.getEditDeleteDropdown()[5]).perform()

        # actions.move_to_element_with_offset(self.getEditDeleteDropdown()[6],100,-700).perform()
        self.getEditDeleteDropdown()[0].click()
        time.sleep(10)
        rows = self.getDeleteButton()
        print('lenght:', rows.__len__() - 1)
        print('text:', rows[rows.__len__() - 1].get_attribute('class'))
        time.sleep(5)
        rows[0].click()
        time.sleep(5)
        self.getConfirmDelete().click()
        time.sleep(10)

    def validateBudgetEntry(self, activity, category, subCategory, amount, date, approver, entity, reference,
                            expenseFor,
                            expenseModule, expenseDetails):
        time.sleep(2)
        actions = ActionChains(self.driver)
        time.sleep(3)
        rows = self.getEditDeleteDropdown()
        print('text:', rows.__len__)
        actions.move_to_element(self.getEditDeleteDropdown()[5]).perform()
        time.sleep(3)
        self.getEditDeleteDropdown()[0].click()
        time.sleep(3)
        rows = self.getBrowseActivityButton()
        time.sleep(2)
        rows[0].click()
        time.sleep(2)

        newActivity = self.getValidateActivity().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newActivity)
        # print('get by text:', self.getValidateActivity().get_attribute("text"))
        assert activity == newActivity
        print("activity entered  matching")

        newCategory = self.getValidateCategory().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newCategory)
        assert category == newCategory
        print("category entered  matching")

        newSubCategory = self.getValidateSubCategory().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newSubCategory)
        assert subCategory == newSubCategory
        print("SubCategory entered  matching")

        newAmount = self.getValidateAmount().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newAmount)
        assert amount == newAmount
        print("Amount entered  matching")

        newApprover = self.getValidateApprover().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newApprover)
        assert approver == newApprover
        print("Approver entered  matching")

        newReference = self.getValidateReference().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newReference)
        assert reference == newReference
        print("Reference entered  matching")

        newExpenseDetails = self.getValidateExpenseDetails().get_attribute("innerHTML").strip()
        print('get by innerHTML:', newExpenseDetails)
        assert expenseDetails == newExpenseDetails
        print("ExpenseDetails entered  matching")

        # print('get by text:', self.getValidateDate().get_attribute("text"))

        newDate = self.getValidateDate().get_attribute("textContent").strip()
        formattedDate = datetime.strptime(newDate, '%d %b %Y').strftime('%d/%m/%Y')
        print('get by textContent:', formattedDate)
        assert date == formattedDate
        print("Date entered  matching")
        print(date)
        print(formattedDate)
        # except AssertionError:
        # print("Date entered  not matching")
