import time

from selenium.webdriver.common.by import By

from PageObjects.HomePage import HomePage


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
    Email = (By.XPATH, "//input[@placeholder='Username']")
    Password = (By.XPATH, "//input[@placeholder='Password']")
    Submit = (By.XPATH, "//button[contains(text(),' Log In ')]")

    def getElementByName(self, name):
        return f"//input[@placeholder='{name}']"



    def getEmail(self):
        return self.driver.find_element(*LoginPage.Email)

    def getPassword(self):
        return self.driver.find_element(*LoginPage.Password)

    def getSubmit(self):
        return self.driver.find_element(*LoginPage.Submit)

    def login(self, email, password):
        time.sleep(3)
        self.getEmail().send_keys(email)
        time.sleep(3)
        self.getPassword().send_keys(password)
        time.sleep(3)
        self.getSubmit().click()
        time.sleep(5)
        homePage = HomePage(self.driver)
        time.sleep(5)
        return homePage




