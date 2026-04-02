from asyncio import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage


class LoanApplicantSignUp(BasePage):
    # LoanApplicant Login Page
    linktext_signup = (By.ID,"signupLink")
    field_LoanApplicant = (By.ID, "loanApplicantSignupButton")
    textbox_fullname = (By.XPATH, "//input[@formcontrolname='full_name']")
    textbox_mobilenumber = (By.XPATH, "//input[@formcontrolname='mobile']")
    textbox_email = (By.XPATH, "//input[@formcontrolname='email']")
    textbox_PANNumber =  (By.XPATH, "//input[@formcontrolname='pan']")
    button_SendOTP = (By.ID, "send-otp-button")  
    textbox_otpfield = (By.ID, "otp-input")  
    button_VerifyOTP = (By.ID, "verify-otp-button")   
    button_ResendOTP = (By.ID, "resend-otp-button") 
    button_Reset = (By.ID, "reset-form-button")


    def clickOnSignupLinktext(self):
        self.click(self.linktext_signup)

    def clickOnLoanApplicantOption(self):
        self.click(self.field_LoanApplicant)

    def enterFullName(self, fullname):   
       self.send_keys(self.textbox_fullname, fullname)

    def enterMobilenumber(self, mobilenumber):
        self.send_keys(self.textbox_mobilenumber, mobilenumber)

    def enterEmailaddress(self, emailaddress):      
       self.send_keys(self.textbox_email, emailaddress)

    def enterPANNumber(self, pannumber):
        self.send_keys(self.textbox_PANNumber, pannumber)
    

    def clickOnSendOTPButton(self):      
        self.click(self.button_SendOTP)

    def enterOTP(self, otp):
        self.send_keys(self.textbox_otpfield, otp)

    def clickOnLoginButton(self):
        self.click(self.button_login)

    def clickOnResendOTPButton(self):
        self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        self.click(self.button_Reset)

    def clickOnVerifyOTP(self):
        self.click(self.button_VerifyOTP)


      