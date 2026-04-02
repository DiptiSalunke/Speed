from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DSAAssociateSignup(BasePage):
    
     linktext_signup = (By.ID, "signupLink")
     button_Associate = (By.ID, "associateSignupButton")
     
     radiobutton_DSAAssociate=(By.ID,"dsaAssociateRadioBtn-input")
     textbox_fullname = (By.ID, "full-name-input")
     textbox_mobilenumber = (By.ID, "mobile-number-input")
     textbox_emailAddress = (By.ID, "email-input")
     

     textbox_PANNumber =  (By.ID, "pan-input")

     button_SendOTP = (By.ID, "send-otp-button")
     Signin_btn=(By.ID,"signin-link")
     textbox_otpfield = (By.ID, "mobile-otp-input")
     button_VerifyOTP = (By.ID, "verify-otp-button")
     button_ResendOTP = (By.ID, "resend-otp-button")
     button_Reset = (By.ID, "reset-form-icon")
     
     error_message_allreadyregistered_pan=(By.ID,"errorLabel")


     

     def clickOnSignupLinktext(self):
        #self.driver.find_element(By.XPATH, self.button_staff_xpath).click()

        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.linktext_signup_xpath))).click()
       
        self.click(self.linktext_signup)

     def clickOnAssociateOption(self):
        
        self.click(self.button_Associate)
        self.click(self.radiobutton_DSAAssociate)

     def enterFullName(self, fullname):
       
        self.send_keys(self.textbox_fullname, fullname)

     def enterMobilenumber(self, mobilenumber):
        

        

        self.send_keys(self.textbox_mobilenumber, mobilenumber)

     def enterEmailaddress(self, emailaddress):
        
       
        self.send_keys(self.textbox_emailAddress, emailaddress)
        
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
        #self.wait.until(EC.element_to_be_clickable((By.ID, "verify-otp-button"))).click()

        self.click(self.button_VerifyOTP)

     def fillSignUpDetails(self, fullname, mobilenumber, email, pannumber,otp):
        self.enterFullName(fullname)
        self.enterMobilenumber(mobilenumber)
        self.enterEmailaddress(email)
        self.enterPANNumber(pannumber)
        self.clickOnSendOTPButton()
        time.sleep(2)
        self.enterOTP(otp)
        #time.sleep(5)
        self.clickOnVerifyOTP()

     def FillSignUpDetailsinvalidPan(self, fullname, mobilenumber, email, invalidpannumber,otp):
        self.enterFullName(fullname)
        self.enterMobilenumber(mobilenumber)
        self.enterEmailaddress(email)
        self.enterPANNumber(invalidpannumber)
        self.clickOnSendOTPButton()
        


    