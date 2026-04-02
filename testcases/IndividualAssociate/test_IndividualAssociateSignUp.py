import random
import string
import time
from venv import logger
import pytest
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateSignUp import IndividualAssociateSignUp
from SPEEDAutomation.Helper.CommonMethods import CommonMethods
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By
import os
from utilities import XLUtils


class TestIndividualAssociateSignUp:
    baseURL = ReadConfig.getApplicationUrl()
    #mobilenumber = 9999888888
    #emailaddress ="dipti.salunke@viklele.com"
    #pannumber = "KJGHH0875W"
    otp = 12345
    invalidOTP = 54321
    alreadyregisteredpannumber = "CKLPS3040P"
    alreadyregisteredmobilenumber = 9999999999
    expected_error_message_ = "This mobile number is already associated with an account."
    invalidpannumber = "SDFWG5678Y"

    @pytest.mark.test
    def test_8624_IASignupPage_SendOTPFunctionality(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        self.CM = CommonMethods(self.driver)
        self.CM.extractingPANDetails()

        #time.sleep(5)
        '''logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")

        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Send OTP button")
        assert True
        logger.info("Test Case Passed")'''

    def test_8628_IASignupPage_Enter_invalid_OTP_Verify_OTP_click_on_Individual_Signup_displays_error_message(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IAR = IndividualAssociateSignUp(self.driver)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Select Individual Associate Option")
        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()

        logger.info("Enter invalid OTP")
        self.IAR.enterOTP(self.invalidOTP)
        
        logger.info("Click on Verify OTP button button")
        self.IAR.clickOnVerifyButton()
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


    def test_8638_IASignupPage_OTP_on_Individual_signup_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        self.driver.close()
        logger.info("OTP should be delivered to the requested user within time")
        assert True
        logger.info("Test Case Passed")


    def test_8626_IASignupPage_ReSendOTPFunctionality(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()
        '''self.IAR.enterMobilenumber(self.mobilenumber)
        self.IAR.enterEmailaddress(self.emailaddress)
        self.IAR.enterPANNumber(self.pannumber)'''

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")

        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")
        
        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        logger.info("User should be sent OTP and OTP field should be displayed with Resend OTP and Verify OTP button")
        time.sleep(2)
        logger.info("Enter OTP")
        self.IAR.enterOTP(self.otp)
        logger.info("User should be able to enter OTP in OTP field")

        logger.info("Click on Resend OTP button")
        self.IAR.clickOnResendOTPButton()

        self.driver.close()
        logger.info("User should be able to Resend OTP and Success message should be displayed")
        assert True
        logger.info("Test Case Passed")

        
    def test_8625_IASignupPage_VerifyOTPButtonFunctionality(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        #time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()
                
        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        
        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        logger.info("User should be able to Sent OTP and OTP field should be displayed with Resend OTP and Verify OTP button")

        #time.sleep(2)
        logger.info("Enter OTP")
        self.IAR.enterOTP(self.otp)
        logger.info("User should be able to enter OTP in OTP field")

        logger.info("Click on Verify OTP button")
        self.IAR.clickOnVerifyButton()
        #time.sleep(5)
        self.driver.implicitly_wait(10)
        actPageName = self.driver.find_element(By.XPATH, "//span[.=' » PAN & Profile Details']").text
       
        #actPageName = self.driver.find_element(By.XPATH, " //span[text()=' » PAN & Profile Details']").text
      
        print(actPageName)

        expectedPageName = "» PAN & Profile Details"

        if(actPageName==expectedPageName):
             print("User is on PAN & Profile Details page of Individual Associate Registration")
             self.driver.close()
             assert True
             logger.info("User is on " +actPageName+ " page")
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_VerifyOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False


    @pytest.mark.sanity     
    def test_8627_IASignupPage_Enter_valid_OTP_Verify_OTP_click_on_Individual_Signup_verifies_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        self.driver.implicitly_wait(10)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()
        '''self.IAR.enterMobilenumber(self.mobilenumber)
        self.IAR.enterEmailaddress(self.emailaddress)
        self.IAR.enterPANNumber(self.pannumber)'''
        
        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        
        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        logger.info("User should be able to Sent OTP and OTP field should be displayed with Resend OTP and Verify OTP button")

        time.sleep(2)
        logger.info("Enter OTP")
        self.IAR.enterOTP(self.otp)
        logger.info("User should be able to enter OTP in OTP field")

        logger.info("Click on Verify OTP button")
        self.IAR.clickOnVerifyButton()
        time.sleep(5)
        actPageName = self.driver.find_element(By.XPATH, "//span[.=' » PAN & Profile Details']").text
        print(actPageName)

        expectedPageName = "» PAN & Profile Details"

        if(actPageName==expectedPageName):
             print("User is on PAN & Profile Details page of Individual Associate Registration")
             self.driver.close()
             assert True
             logger.info("User is on " +actPageName+ " page")
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_VerifyOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False

    def test_8649_IASignUpPage_PANAlreadyRegistered(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")

        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")
        
        logger.info("Enter PAN number which has already registered")
        self.IAR.enterPANNumber(self.alreadyregisteredpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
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
            self.driver.save_screenshot(".\\Screenshots\\"+"test_AlreadyRegPAN_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    def test_8648_IASignUpPage_MobileNoAlreadyRegistered(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number which has already registered")
        self.IAR.enterMobilenumber(self.alreadyregisteredmobilenumber)
        logger.info("User should be able to enter mobile number")

        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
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
    
    
    def test_10691_IASignUpPage_EnteredInvalidPANNumber(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(5)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()

        logger.info("Enter valid Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")

        logger.info("Enter valid Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter invalid PAN number")
        self.IAR.enterPANNumber(self.invalidpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "Invalid PAN Number"

        if(actualErrorMsg == expectedErrorMsg):
            print("Invalid PAN Number.")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_InvalidPan_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    def test_9852_Reset_button_click_on_Individual_Signup_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.IAR = IndividualAssociateSignUp(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.IAR.clickOnSignupLinktext()
        logger.info("Selecting Individual Associate option")
        self.IAR.clickOnIndividualAssociateOption()


        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.IAR.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.IAR.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.IAR.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.IAR.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        time.sleep(2)
        logger.info("Click on Reset button from the left corner of Associate Signup page")
        self.IAR.clickOnResetButton()
        logger.info("User is redirected to the Associate Signup without OTP field and Mobile Number, Email and PAN Number fields should be editable")
        self.driver.close()
        assert True
        logger.info("Test Case Passed")









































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

def random_generator_for_personal_pan():
    letters = string.ascii_uppercase
    digits = string.digits
    pan = (
        ''.join(random.choice(letters) for _ in range(3)) +  # 1–3
        'P' +                                                  # 4th
        random.choice(letters) +                              # 5th
        ''.join(random.choice(digits) for _ in range(4)) +   # 6–9
        random.choice(letters)                                # 10th
    )
    return pan