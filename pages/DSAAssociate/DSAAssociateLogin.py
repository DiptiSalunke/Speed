from asyncio import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage


class DSAAssociateLogin(BasePage):
    # DSAAssociate Login Page
   # button_DSAAssociate_chkbox=(By.xpath,"//input[@id='dsaAssociateRadioBtn-input']")
    button_DSAAssociate = (By.XPATH,"//button[text()=' DSA Associate ']")
    textbox_mobilenumber = (By.XPATH, "//input[@placeholder='Enter Mobile Number']")
    button_SendOTP = (By.XPATH, "//span[text()=' Send OTP ']")
    textbox_otpfield = (By.XPATH, "//input[@placeholder='Enter OTP']")
    button_login = (By.XPATH, "//span[text() =' Login ']")
    button_ResendOTP = (By.XPATH, "//span[text()=' Resend OTP ']")
    button_Reset = (By.XPATH, "//mat-icon[text()='arrow_back']")


    def clickOnDSAAssociateOption(self):
        #self.driver.find_element(By.XPATH, self.button_staff_xpath).click()

        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_individualAssociate_xpath))).click()

        self.click(self.button_DSAAssociate)
        


    def enterMobilenumber(self, mobilenumber):
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).clear()
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).send_keys(mobilenumber)

        '''mobile_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_mobilenumber_xpath)))
        mobile_input.clear()
        mobile_input.send_keys(mobilenumber)'''
        self.send_keys(self.textbox_mobilenumber, mobilenumber)
        


    def clickOnSendOTPButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        self.click(self.button_SendOTP)


    def enterOTP(self, otp):
        #self.driver.find_element(By.XPATH, self.textbox_otpfield_xpath).send_keys(otp)

        '''otp_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_otpfield_xpath)))
        otp_input.clear()
        otp_input.send_keys(otp)'''
        self.send_keys(self.textbox_otpfield, otp)

    def clickOnLoginButton(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_login_xpath))).click()
        self.click(self.button_login)

        #self.driver.find_element(By.XPATH, self.button_login_xpath).click()
    def clickOnResendOTPButton(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_ResendOTP_xpath))).click()
        self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        self.click(self.button_Reset)