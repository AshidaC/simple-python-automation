import time
from selenium.webdriver.common.by import By

from PageObjects.Analytics import Analytics
from PageObjects.BudgetManagement import BudgetManagement
from PageObjects.TimeManagement import TimeManagement


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    # driver.find_element_by_xpath(f"//a[contains(@title,'{module}')]").click()
    def getModule(self, module):
        return self.driver.find_element(By.XPATH, f"//span[contains(text(),'{module}')]")

    # driver.find_element_by_xpath(f"//a[contains( text(),'{submodule}')]").click()
    def getSubModule(self, submodule):
        return self.driver.find_element(By.XPATH, f"//span[contains(text(),'{submodule}')]")

    # driver.find_element_by_xpath(f"//a[contains(text(),'{section}')]").click()
    def getSection(self, section):
        return self.driver.find_element(By.XPATH, f"//span[contains(text(),'{section}')]")

    def navigateToModule(self, module, submodule, section):
        time.sleep(2)
        self.getModule(module).click()
        time.sleep(2)
        if submodule:
            time.sleep(2)
            self.getSubModule(submodule).click()
        time.sleep(2)
        if section:
            time.sleep(2)
            self.getSection(section).click()
        return self.getPageObject(module)

    def getPageObject(self, module):
        switcher = {
            "Time Management": TimeManagement(self.driver),
            "Budget Management": BudgetManagement(self.driver),
            "Analytics": Analytics(self.driver)
        }
        return switcher.get(module, HomePage(self.driver))
