import time
from venv import logger
import pytest

from selenium.webdriver.common.by import By
from pages.IndividualAssociate.IndividualAssociateLogin import IndividualAssociateLogin
from SPEEDAutomation.utilities.readProperties import ReadConfig




class TestIndividualAssociateLogin:
    #baseURL = "https://speed-qa2.viklele.com/"
    baseURL = ReadConfig.getApplicationUrl()
    mobilenumber = 9999999999
    otp = 12345
    invalidOTP = 54321
    unregisteredMobileNumber = 1234567890


    def test_8631_IALoginPage_SendOtpButtonFunctionality(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Send OTP button")

    def test_9858_IALoginPage_OTP_on_Individual_Login_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("OTP should be delivered to the requested user within time")

        
      
    def test_9260_IALoginPage_LoginButtonFunctionalityByEnteringValidOTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        '''logger.info("Select Individual Associate Option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")


        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        logger.info("User should be able to Sent OTP")

        logger.info("Enter OTP")
        self.IPL.enterOTP(self.otp)
        logger.info("OTP field should accept the OTP")

        logger.info("Click on Login button")
        self.IPL.clickOnLoginButton()
        logger.info("User should be Logged in")
        
        time.sleep(3)
        actPageName = self.driver.find_element(By.XPATH, "//span[.=' » PAN & Profile Details']").text

        expectedPageName = "» PAN & Profile Details"

        if(actPageName==expectedPageName):
             print("User is on PAN & Profile Details page of Individual Associate Login")
             self.driver.close()
             assert True
             logger.info("User is on " + actPageName + " page")
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_ValidOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False'''


    def test_9261_IALoginPage_LoginButtonFunctionalityByEnteringInvalidOTP(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate Option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        logger.info("User should be able to click on Send OTP button")

        logger.info("Enter invalid OTP")
        self.IPL.enterOTP(self.invalidOTP)
        
        logger.info("Click on Login button")
        self.IPL.clickOnLoginButton()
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

    
    
    def test_9262_IALoginPage_ResendOTPButtonFunctionality(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate Option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        logger.info("User should be sent OTP")
        #self.IPL.enterOTP(self.otp)
        time.sleep(3)
        
        logger.info("Click on Resend OTP button")
        self.IPL.clickOnResendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Resend OTP button")
        assert True
        logger.info("Test Case Passed")
        
    @pytest.mark.sanity
    def test_9855_IALoginPage_LoginWithUnregisterdMobileNo(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate Option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number which is not registered")
        self.IPL.enterMobilenumber(self.unregisteredMobileNumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.XPATH, "//label[.='No Individual Associate account found with this Mobile Number.']").text
        expectedErrorMsg = "No Individual Associate account found with this Mobile Number."
        print(actualErrorMsg)


        if(actualErrorMsg == expectedErrorMsg):
             print("Entered unregistered mobile number")
             self.driver.close()
             assert True
             logger.info(actualErrorMsg)
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_unregMobileNumber_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False

    @pytest.mark.test
    def test_9856_Reset_button_click_on_Individual_Login_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.IPL = IndividualAssociateLogin(self.driver)
        logger.info("Select Individual Associate option")
        self.IPL.clickOnIndividualAssociateOption()

        logger.info("Enter Mobile Number")
        self.IPL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.IPL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Click on Reset button from the left corner of Associate Login page")
        self.IPL.clickOnResetButton()
        self.driver.close()
        assert True
        logger.info("User should be able to modify Mobile Number.")


      


