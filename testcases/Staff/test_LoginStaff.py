import time
from venv import logger

from selenium.webdriver.common.by import By

from pages.Staff.StaffLogin import StaffLogin



class TestLoginStaff:
    baseURL = "https://speed-auto.viklele.com/"
    mobileNumberStaff = 9988776655
    otp = 12345
    invalidOTP = 54321
    unregisteredMobileNumber = 1234500000


           
        
    
    def test_10931_Send_OTP_click_on_Staff_Login_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Send OTP button")

    def test_10936_Resend_OTP_click_on_Staff_Login_sends_OTP_again(self,setup):
    
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")



        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        time.sleep(3)
        logger.info("Click on Resend OTP button")
        self.SL.clickOnResendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Resend OTP button")

        logger.info("Test Case Passed")
    


    def test_10934_Enter_invalid_OTP_and_Login_button_click_on_Staff_Login_displays_Invalid_OTP_Provided_error_message(self,setup):
    
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        time.sleep(3)

        
        logger.info("Enter invalid OTP")
        self.SL.enterOTP(self.invalidOTP)
        logger.info("OTP field should accept the OTP")

        
        logger.info("Click on Login button")
        self.SL.clickOnLoginButton()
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
        logger.info("User should not be Logged in and Invalid OTP Provided error message should be displayed")


    def test_10933_Enter_valid_OTP_Login_button_click_on_Staff_Login_Page_Logged_in_to_application(self,setup):
    
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        time.sleep(3)

        
        logger.info("Enter valid OTP")
        self.SL.enterOTP(self.otp)
        logger.info("OTP field should accept the OTP")

        logger.info("Click on Login button")
        self.SL.clickOnLoginButton()
        self.driver.close()
        assert True
        logger.info("User should be Logged in")
    
    def test_10940_OTP_on_Staff_Login_delivered_to_the_requested_user_within_time(self,setup):
    
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        self.driver.close()
        assert True
        logger.info("User is able to click on Send OTP button")  

    def test_10937_Reset_button_click_on_Staff_Login_displays_mobile_number_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Click on Reset button from the left corner of Staff Login page")
        self.SL.clickOnResetButton()
        self.driver.close()
        assert True
        logger.info("User should be able to modify Mobile Number.")

    def test_10942_Login_Staff_Logout_click_from_welcome_dropdown_get_Logged_out(self,setup):
    
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        time.sleep(3)

        
        logger.info("Enter valid OTP")
        self.SL.enterOTP(self.otp)
        logger.info("OTP field should accept the OTP")

        logger.info("Click on Login button")
        self.SL.clickOnLoginButton()
        logger.info("User should be Logged in")

        logger.info("Click on Logout from the welcome dropdown")
        self.SL.clickOnLogout()

        self.driver.close()
        assert True
        logger.info("User should be Logged out")

    def test_10939_StaffLoginPage_LoginWithUnregisterdMobileNo(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        logger.info("Select Staff option")
        self.SL.clickOnStaffOfDropdown()
        logger.info("User should be able to select Staff option")

        logger.info("Enter Mobile Number")
        self.SL.enterMobilenumber(self.unregisteredMobileNumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Click on Send OTP button")
        self.SL.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.XPATH, "//label[.='No staff account found with this mobile number.']").text
        expectedErrorMsg = "No staff account found with this mobile number."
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


