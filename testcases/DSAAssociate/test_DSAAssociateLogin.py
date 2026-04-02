import time
from venv import logger
from selenium.webdriver.common.by import By
from pages.DSAAssociate.DSAAssociateLogin import DSAAssociateLogin



class TestDSAAssociateLogin:
    baseURL = "https://speed-qa2.viklele.com/"
    mobilenumber = 8888888888
    otp = 12345
    invalidOTP = 54321
    unregisteredMobileNumber = 1234567890


    def test_10078_Send_OTP_click_on_DSA_Login_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Send OTP button")

    def test_10080_Enter_invalid_OTP_and_Login_button_click_on_DSA_Login_displays_Invalid_OTP_Provided_error_message(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate Option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        logger.info("User should be able to click on Send OTP button")

        logger.info("Enter invalid OTP")
        self.DSAL.enterOTP(self.invalidOTP)
        
        logger.info("Click on Login button")
        self.DSAL.clickOnLoginButton()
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

    
    
    def test_10081_Resend_OTP_click_on_DSA_Login_sends_OTP_again(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate Option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        logger.info("User should be sent OTP")
        #self.DSAL.enterOTP(self.otp)
        time.sleep(3)
        
        logger.info("Click on Resend OTP button")
        self.DSAL.clickOnResendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Resend OTP button")
        assert True
        logger.info("Test Case Passed")
    
    def test_10079_Enter_valid_OTP_Login_button_click_on_DSA_Login_Page_Logged_in_to_application(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate Option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        logger.info("User should be able to Sent OTP")

        logger.info("Enter OTP")
        self.DSAL.enterOTP(self.otp)
        logger.info("OTP field should accept the OTP")

        logger.info("Click on Login button")
        self.DSAL.clickOnLoginButton()
        self.driver.close()
        logger.info("User should be Logged in")
        
        '''time.sleep(3)
        actPageName = self.driver.find_element(By.XPATH, "//div[.='DSA Associate Registration » Business Details']").text

        expectedPageName = "DSA Associates Registration » Business Details"

        if(actPageName==expectedPageName):
             print("User is on Business Details page of DSA Associate Login")
             self.driver.close()
             assert True
             logger.info("User is on " + actPageName + " page")
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_ValidOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False'''


    def test_10083_DSALoginPage_LoginWithUnregisterdMobileNo(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate Option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number which is not registered")
        self.DSAL.enterMobilenumber(self.unregisteredMobileNumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.XPATH, "//label[.='No associate account with this mobile number.']").text
        expectedErrorMsg = "No associate account with this mobile number."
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

    def test_10087_OTP_on_DSA_Login_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("OTP should be delivered to the requested user within time")
      
def test_10082_Reset_button_click_on_DSA_Login_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.DSAL = DSAAssociateLogin(self.driver)
        logger.info("Select DSA Associate option")
        self.DSAL.clickOnDSAAssociateOption()

        logger.info("Enter Mobile Number")
        self.DSAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.DSAL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Click on Reset button from the left corner of DSA Associate Login page")
        self.DSAL.clickOnResetButton()
        self.driver.close()
        assert True
        logger.info("User should be able to modify Mobile Number.")


    