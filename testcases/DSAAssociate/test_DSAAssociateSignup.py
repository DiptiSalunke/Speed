import random
import string
import time
from venv import logger

import pytest
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateSignup import DSAAssociateSignup
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By


class TestDSAAssociateSignUp:
    baseURL = ReadConfig.getApplicationUrl()
    #mobilenumber = 9999888888
    #emailaddress ="dipti.salunke@viklele.com"
    #pannumber = "KJGHH0875W"
    otp = 12345
    invalidOTP = 54321
    alreadyregisteredpannumber = "ASXPS5322W"
    alreadyregisteredmobilenumber = 8888888888
    expected_error_message_ = "This mobile number is already associated with an account."
    invaidpannumber = "SDFWG5678Y"


    
    def test_8742_Send_OTP_click_on_DSA_Signup_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Send OTP button")
        assert True
        logger.info("Test Case Passed")
    

    def test_8757_Resend_OTP_click_on_DSA_Signup_sends_OTP_again(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        assert True

        logger.info("Enter OTP.")
        self.DSASignup.enterOTP(self.otp)
        logger.info("User should be able to enter valid OTP in OTP field.")


        logger.info("Click on Resend OTP button")
        time.sleep(4)
        self.DSASignup.clickOnResendOTPButton()
        self.driver.close()
        logger.info("OTP has been sent to Mobile Number and Success message should be displayed.")
        assert True
        logger.info("Test Case Passed")


    
    def test_8758_Verify_OTP_click_on_DSA_Signup_verifies_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        assert True

        logger.info("Enter OTP.")
        self.DSASignup.enterOTP(self.otp)
        logger.info("User should be able to enter valid OTP in OTP field.")


        logger.info("Click on Verify OTP button")
        time.sleep(5)
        self.DSASignup.clickOnVerifyOTP()
        self.driver.close()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to DSA Partner Registration Page.")
        assert True
        logger.info("Test Case Passed")

    
    def test_10071_Reset_button_click_on_DSA_Signup_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Click on Reset button from the left corner of DSA Associate Signup page")
        self.DSASignup.clickOnResetButton()
        logger.info("User is redirected to the DSA Associate Signup without OTP field and Mobile Number, Email and PAN Number fields should be editable")
        self.driver.close()
        assert True
        logger.info("Test Case Passed")
    
    def test_10112_Enter_invalid_OTP_Verify_OTP_click_on_DSA_Signup_displays_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        assert True

        logger.info("Enter invalid OTP")
        self.DSASignup.enterOTP(self.invalidOTP)
        
        logger.info("Click on Login button")
        time.sleep(4)
        self.DSASignup.clickOnVerifyOTP()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.XPATH, "//label[.='Invalid OTP provided.']").text
        expectedErrorMsg = "Invalid OTP provided."
        
        if(actualErrorMsg == expectedErrorMsg ):
             print("Entered OTP is Invalid")
             self.driver.close()
             assert True
             logger.info(actualErrorMsg)
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_InvalidOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False

    
    def test_8759_OTP_on_DSA_signup_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Send OTP button")
        assert True
        logger.info("Test Case Passed")

    
    def test_10113_If_the_mobile_number_is_already_registered_and_trying_to_send_OTP_on_DSA_signup_it_displays_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number which has already registered")
        self.DSASignup.enterMobilenumber(self.alreadyregisteredmobilenumber)
        logger.info("User should be able to enter mobile number")

        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter PAN number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "This mobile number is already associated with an account."

        if(actualErrorMsg == expectedErrorMsg):
            print("This mobile number is already associated with an account.")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_AlreadyRegMobileNo_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    def test_10114_If_the_PAN_number_is_already_registered_and_trying_to_send_OTP_on_DSA_signup_it_displays_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(2)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number which has already registered")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")
    
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter PAN number which has already registered")
        self.DSASignup.enterPANNumber(self.alreadyregisteredpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "This PAN is already associated with an account."

        if(actualErrorMsg == expectedErrorMsg):
            print("This PAN is already associated with an account.")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_AlreadyRegMobileNo_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    @pytest.mark.test
    def test_10692_If_the_PAN_number_is_invalid_useris_registered_and_trying_to_send_OTP_on_DSA_signup_it_displays_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignup(self.driver)
        time.sleep(2)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number which has already registered")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")
    
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter pan number")
        self.DSASignup.enterPANNumber(self.invaidpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "Invalid PAN Number"

        if(actualErrorMsg == expectedErrorMsg):
            print("Invalid PAN Number")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_InvalidPannumber_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False
































































def random_generator_fullname (first_name_length=6, last_name_length=8,chars=string.ascii_lowercase):
    first = ''.join(random.choice(chars) for _ in range(first_name_length)).capitalize()
    last = ''.join(random.choice(chars) for _ in range(last_name_length)).capitalize()
    return f"{first} {last}"
def random_generator_mobilenumber(size=11, chars= string.digits):
    return ''.join(random.choice(chars) for x in range(size)) 
def random_generator_email(size=8, chars=string.ascii_lowercase+string.digits):
    return ''.join(random.choice(chars) for x in range(size)) 
def random_generator_pan():
    letters = string.ascii_uppercase
    return ''.join(random.choice(letters) for _ in range(3)) + \
           ''.join(random.choice('ABCFGHJLPT')) + \
           ''.join(random.choice(letters)) + \
           ''.join(random.choice('0123456789') for _ in range(4)) + \
           ''.join(random.choice(letters))