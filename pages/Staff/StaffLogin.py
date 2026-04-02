import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from SPEEDAutomation.pages.Base import BasePage


class StaffLogin(BasePage):
    # Staff Login Page
    button_staff = (By.XPATH, "//button[text()=' Staff ']")
    textbox_mobileNumberStaff = (By.XPATH,"//input[@type='text']")
    button_SendOTP = (By.XPATH, "//span[text()=' Send OTP ']")
    textbox_otpFieldStaff = (By.XPATH,"//input[@placeholder='Enter OTP']")
    button_login = (By.XPATH,"//span[text() =' Login ']")
    button_ResendOTP = (By.XPATH, "//span[text()=' Resend OTP ']")
    button_Reset = (By.XPATH, "//mat-icon[text()='arrow_back']")
    
    dropdown_welcome = (By.XPATH, "(//mat-icon[text()='expand_more'])[3]")
    dropdownvalue_Logout = (By.XPATH, "//span[text()='Log Out']")


    '''def __init__(self,driver):

        self.driver=driver
        self.wait = WebDriverWait(driver, 10)'''


    def clickOnStaffOfDropdown(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_staff))).click()

      #  self.driver.find_element(By.XPATH, self.button_staff_xpath).click()

        self.click(self.button_staff)



    '''def enterMobilenumber(self, mobileNumberStaff):
        #self.driver.find_element(By.XPATH, self.textbox_mobileNumberStaff_xpath).clear()
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).send_keys(mobilenumber)

       mobile_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_mobileNumberStaff_xpath)))
        mobile_input.clear()
        mobile_input.send_keys(mobileNumberStaff)
        self.send_keys(self.textbox_mobileNumberStaff_xpath, mobileNumberStaff)


    def clickOnSendOTPButton(self):
        self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        #time.sleep(5)

    def enterOTP(self, otp):
        #self.driver.find_element(By.XPATH, self.textbox_otpfield_xpath).send_keys(otp)

        otp_input = self.wait.until(EC.presence_of_element_located((By.ID, self.textbox_otpFieldStaff)))
        otp_input.clear()
        otp_input.send_keys(otp)

        self.send_keys(self.textbox_otpFieldStaff_xpath, otp)


    def clickOnLoginButton(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_login_xpath))).click()

        #self.driver.find_element(By.XPATH, self.button_login_xpath).click()

    def clickOnResendOTPButton(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_ResendOTP_xpath))).click()
        self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        self.click(self.button_Reset)'''

    def enterMobilenumber(self, mobileNumberStaff):
        
        self.send_keys(self.textbox_mobileNumberStaff, mobileNumberStaff)
        


    def clickOnSendOTPButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        self.click(self.button_SendOTP)


    def enterOTP(self, otp):
        #self.driver.find_element(By.XPATH, self.textbox_otpfield_xpath).send_keys(otp)

        '''otp_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_otpfield_xpath)))
        otp_input.clear()
        otp_input.send_keys(otp)'''
        self.send_keys(self.textbox_otpFieldStaff, otp)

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

    def clickOnLogout(self):
        self.click(self.dropdown_welcome)
        self.click(self.dropdownvalue_Logout)