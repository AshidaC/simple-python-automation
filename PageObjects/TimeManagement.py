import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select


class TimeManagement:
    def __init__(self, driver):
        self.driver = driver

    AddTime = (By.XPATH, "//button[contains(text(),' Add Time ')]")
    # ProjectType = (By.XPATH, "//button[@class='ngx-dropdown-button']")
    # Project = (By.XPATH, "//select[@name='project']")
    EntryDate = (By.NAME, "daterangeInput")
    StartTimePicker = (By.XPATH, "//app-time-picker[@formcontrolname='start_time']")
    StartTimeInput = (By.XPATH, "//app-time-picker[@formcontrolname='start_time']/input")
    # StartTime = (By.XPATH, "//input[@class='form-control ng-pristine ng-valid ng-touched']")
    # CancelButton = (By.XPATH, "//span[contains(text(),'Cancel')]")
    # EndTime = (By.NAME, "end_time")
    EndTimePicker = (By.XPATH, "//app-time-picker[@formcontrolname='end_time']")
    EndTimeInput = (By.XPATH, "//app-time-picker[@formcontrolname='end_time']/input")
    Comments = (By.XPATH, "//div[@id='text']/div/p")
    # SaveChanges = (By.XPATH, "//button[contains(text(),' Save ')]"[0])
    DetailsButton = (By.XPATH, "//a[contains(text(),'Details')]")
    EditDeleteDropdown = (By.XPATH, "//span[@data-toggle='dropdown']")
    EditButton = (By.XPATH, "//a[@data-href='/time-sheet/0/edit']")
    DeleteButton = (By.XPATH, "//a[@class='dropdown-item text-danger delete_action_view']")
    OkButton = (By.XPATH, "//button[contains(text(),'OK')]")

    def getAddTimeButton(self):
        return self.driver.find_element(*TimeManagement.AddTime)

    def getProjectTypeDropdown(self, projectType):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[0].click()
        time.sleep(3)
        # return self.driver.find_element_by_xpath(f"//*[contains(text(),'{projectType}')]")
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{projectType}')]")

    def getProject(self, project):
        time.sleep(3)
        self.driver.find_elements_by_xpath("//button[@class='ngx-dropdown-button']")[1].click()
        time.sleep(3)
        return self.driver.find_element_by_xpath(f"//ul[@class='available-items']/li[contains(text(),'{project}')]")

    def getEntryDate(self):
        return self.driver.find_element(*TimeManagement.EntryDate)

    def getStartTimePicker(self):
        return self.driver.find_element(*TimeManagement.StartTimePicker)

    def getStartTimeInput(self):
        return self.driver.find_element(*TimeManagement.StartTimeInput)

    # def getCancelButton(self):
    #     return self.driver.find_element(*TimeManagement.CancelButton)

    # def getEndTime(self):
    #     return self.driver.find_element(*TimeManagement.EndTime)
    def getEndTimePicker(self):
        return self.driver.find_element(*TimeManagement.EndTimePicker)

    def getEndTimeInput(self):
        return self.driver.find_element(*TimeManagement.EndTimeInput)

    def getComments(self):
        return self.driver.find_element(*TimeManagement.Comments)

    def getSaveChanges(self):
        return self.driver.find_elements_by_xpath("//button[contains(text(),' Save ')]")[1]

    def getDetailsButton(self):
        return self.driver.find_element(*TimeManagement.DetailsButton)

    def getEditDeleteDropdown(self):
        return self.driver.find_elements(*TimeManagement.EditDeleteDropdown)

    def getEditButton(self):
        return self.driver.find_elements(*TimeManagement.EditButton)

    def getDeleteButton(self):
        return self.driver.find_elements(*TimeManagement.DeleteButton)

    def getOkButton(self):
        return self.driver.find_element(*TimeManagement.OkButton)

    def createTimeEntry(self, projectType, project, entryDate, startTime, endTime, Comment):
        time.sleep(5)
        self.getAddTimeButton().click()
        time.sleep(5)
        self.getProjectTypeDropdown(projectType).click()
        time.sleep(5)
        self.getProject(project).click()
        time.sleep(5)
        self.getEntryDate().clear()
        time.sleep(5)
        self.getEntryDate().send_keys(entryDate)
        time.sleep(5)
        self.getEntryDate().send_keys(Keys.TAB)
        time.sleep(5)
        self.getStartTimePicker().click()
        time.sleep(5)
        # self.getCancelButton().click()
        # time.sleep(5)
        self.getStartTimeInput().clear()
        time.sleep(5)
        self.getStartTimeInput().send_keys(startTime)
        time.sleep(5)
        self.getStartTimeInput().send_keys(Keys.ESCAPE)
        time.sleep(5)
        self.getEndTimePicker().click()
        time.sleep(5)
        self.getEndTimeInput().clear()
        time.sleep(5)
        self.getEndTimeInput().send_keys(endTime)
        time.sleep(5)
        self.getEndTimeInput().send_keys(Keys.ESCAPE)
        time.sleep(5)
        # self.getComments().send_keys(Comment)
        self.driver.execute_script("arguments[0].innerText = 'Time entry for TIme ';", self.getComments())
        time.sleep(5)
        self.getSaveChanges().click()
        time.sleep(10)

    def editTimeEntry(self, endTime1):
        time.sleep(5)
        self.getDetailsButton().click()
        time.sleep(5)
        self.getEditDeleteDropdown()[0].click()
        time.sleep(5)
        rows = self.getEditButton()
        time.sleep(5)
        rows[rows.__len__() - 1].click()
        time.sleep(5)
        self.getEndTime().clear()
        time.sleep(5)
        self.getEndTime().send_keys(endTime1)
        time.sleep(5)
        self.getEndTime().send_keys(Keys.TAB)
        time.sleep(5)
        self.getSaveChanges().click()

    def deleteTimeEntry(self, ):
        time.sleep(5)
        self.getDetailsButton().click()
        time.sleep(5)
        self.getEditDeleteDropdown()[0].click()
        time.sleep(5)
        rows = self.getDeleteButton()
        time.sleep(5)
        rows[rows.__len__() - 1].click()
        time.sleep(5)
        self.getOkButton().click()

    def comparator(e1, e2):
        return e1['data-id'] > e2['data-id']

    def getTimeEntry(self):
        timeEntries = self.driver.find_elements_by_xpath("//div[contains(text(),'RiskName30')]")
        # timeEntries.sort()
        print('timeentry', timeEntries[0].get_attribute('data-id'))
        print('timeentry', timeEntries[timeEntries.__len__() - 1].get_attribute('data-id'))
    # array.sort(comparator)
