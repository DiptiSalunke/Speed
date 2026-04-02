
from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage


class IndividualAssociateSignUp(BasePage):
   
    linktext_signup = (By.ID, "signupLink")
    button_Associate = (By.ID, "associateSignupButton")
    radiobutton_individualAssociate = (By.ID, "indvAssociateRadioBtn-input" )
    button_individualAssociate = (By.ID, "individualAssociateSignupButton")  
    textbox_mobilenumber = (By.ID, "mobile-number-input")
    textbox_emailAddress = (By.ID, "email-input")
    textbox_PANNumber = (By.ID, "pan-input")
    button_SendOTP = (By.ID, "send-otp-button")  
    textbox_otpfield = (By.ID, "mobile-otp-input")
    button_VerifyOTP = (By.ID, "verify-otp-button")
    button_ResendOTP = (By.ID, "resend-otp-button")
    button_Reset = (By.ID, "reset-form-icon")  
    '''textbox_givenName = (By.XPATH, "//input[@formcontrolname='given_name']")
    dateOfAnniversary_field = (By.XPATH, "//input[@formcontrolname='doa']")
    educationQualificationDropdown= (By.XPATH, "//mat-label[text()='Educational Qualification']")

    def __init__(self,driver):

        self.driver=driver
        self.wait = WebDriverWait(driver, 10)
        self.timeout = timeout'''

    def clickOnSignupLinktext(self):
        #self.driver.find_element(By.XPATH, self.button_staff_xpath).click()

        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.linktext_signup_xpath))).click()
       
        self.click(self.linktext_signup)

    def clickOnIndividualAssociateOption(self):
        #self.driver.find_element(By.XPATH, self.button_staff_xpath).click()

        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_individualAssociate_xpath))).click()
        self.click(self.button_Associate)
        self.click(self.radiobutton_individualAssociate)


    def enterMobilenumber(self, mobilenumber):
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).clear()
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).send_keys(mobilenumber)

        '''mobile_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_mobilenumber_xpath)))
        mobile_input.clear()
        mobile_input.send_keys(mobilenumber)'''

        self.send_keys(self.textbox_mobilenumber, mobilenumber)

    def enterEmailaddress(self, emailaddress):
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).clear()
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).send_keys(mobilenumber)

       '''email_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_emailAddress_xpath)))
        email_input.clear()
        email_input.send_keys(emailaddress)'''
       
       self.send_keys(self.textbox_emailAddress, emailaddress)

    def enterPANNumber(self, pannumber):
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).clear()
        #self.driver.find_element(By.XPATH, self.textbox_mobilenumber_xpath).send_keys(mobilenumber)

        '''pan_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_PANNumber_xpath)))
        pan_input.clear()
        pan_input.send_keys(pannumber)'''

        self.send_keys(self.textbox_PANNumber, pannumber)
    

    def clickOnSendOTPButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        
        self.click(self.button_SendOTP)


    def enterOTP(self, otp):
        #self.driver.find_element(By.XPATH, self.textbox_otpfield_xpath).send_keys(otp)

        '''otp_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_otpfield_xpath)))
        otp_input.clear()
        otp_input.send_keys(otp)'''

        self.send_keys(self.textbox_otpfield, otp)

    def clickOnVerifyButton(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_VerifyOTP_xpath))).click()

        #self.driver.find_element(By.XPATH, self.button_login_xpath).click()

        self.click(self.button_VerifyOTP)



    def clickOnResendOTPButton(self):
       #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_ResendOTP_xpath))).click()

       self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        self.click(self.button_Reset)

    def fillSignUpDetails(self, mobilenumber, email, pannumber, otp):
        self.enterMobilenumber(mobilenumber)
        self.enterEmailaddress(email)
        self.enterPANNumber(pannumber)
        self.clickOnSendOTPButton()
        time.sleep(2)
        self.enterOTP(otp)
        self.clickOnVerifyButton()
        


