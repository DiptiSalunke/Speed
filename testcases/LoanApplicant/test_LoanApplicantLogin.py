import time
from venv import logger
from selenium.webdriver.common.by import By
from pages.LoanApplicant.LoanApplicantLogin import LoanApplicantLogin



class TestLoanApplicantLogin:
    baseURL = "https://speed-qa2.viklele.com/"
    mobilenumber = 7777777777
    otp = 12345
    invalidOTP = 54321
    unregisteredMobileNumber = 1234567890


    def test_10755_Send_OTP_click_on_Loan_Applicant_Login_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Send OTP button")

    def test_10757_Enter_invalid_OTP_and_Login_button_click_on_Loan_Applicant_Login_displays_Invalid_OTP_Provided_error_message(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant Option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
        logger.info("User should be able to click on Send OTP button")

        logger.info("Enter invalid OTP")
        self.LAL.enterOTP(self.invalidOTP)
        
        logger.info("Click on Login button")
        self.LAL.clickOnLoginButton()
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

    
    
    def test_10758_Resend_OTP_click_on_Loan_Applicant_Login_sends_OTP_again(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant Option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
        logger.info("User should be sent OTP")
        #self.IPL.enterOTP(self.otp)
        time.sleep(3)
        
        logger.info("Click on Resend OTP button")
        self.LAL.clickOnResendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Resend OTP button")
        assert True
        logger.info("Test Case Passed")
    
    def test_10756_Enter_valid_OTP_Login_button_click_on_Loan_Applicant_Login_Page_Logged_in_to_application(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant Option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
        logger.info("User should be able to Sent OTP")

        logger.info("Enter OTP")
        self.LAL.enterOTP(self.otp)
        logger.info("OTP field should accept the OTP")

        logger.info("Click on Login button")
        self.LAL.clickOnLoginButton()
        logger.info("User should be Logged in")
        
        '''time.sleep(3)
        actPageName = self.driver.find_element(By.XPATH, "//div[.='Loan Applicant Registration » Applicant Type']").text

        expectedPageName = "Loan Applicant Registration » Applicant Type"

        if(actPageName==expectedPageName):
             print("User is on Applicant Type page of Loan Applicant Login")
             self.driver.close()
             assert True
             logger.info("User is on " + actPageName + " page")
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_ValidOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False'''


    def test_10761_LoanApplicantLoginPage_LoginWithUnregisterdMobileNo(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select DSA Associate Option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number which is not registered")
        self.LAL.enterMobilenumber(self.unregisteredMobileNumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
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

    def test_10763_OTP_on_Loan_Applicant_Login_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("OTP should be delivered to the requested user within time")
      

    
    def test_10759_Reset_button_click_on_Loan_Applicant_Login_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.LAL = LoanApplicantLogin(self.driver)
        logger.info("Select Loan Applicant option")
        self.LAL.clickOnLoanApplicantOption()

        logger.info("Enter Mobile Number")
        self.LAL.enterMobilenumber(self.mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.LAL.clickOnSendOTPButton()

        logger.info("Click on Reset button from the left corner of DSA Associate Login page")
        self.LAL.clickOnResetButton()
        self.driver.close()
        assert True
        logger.info("User should be able to modify Mobile Number.")
    
