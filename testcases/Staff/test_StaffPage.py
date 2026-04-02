import time
from venv import logger

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Staff.StaffPage import StaffPage
from pages.Staff.StaffLogin import StaffLogin


import random
import string
import time
import pytest
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.readProperties import ReadConfig
from selenium.webdriver.common.keys import Keys



class TestStaffPage:
    baseURL = ReadConfig.getApplicationUrl()
    mobileNumberStaff = 9988776655
    otp = 12345
    invalidOTP = 54321
    unregisteredMobileNumber = 1234500000


    #@pytest.mark.regression
    def test_10956_Enter_valid_data_click_on_Add_button_from_Add_Staff_dialog_should_Add_Active_Staff_into_list(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkTesterRole()
        logger.info("User should be able to check on role")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")

    def test_11131_Enter_valid_data_and_check_Tester_Role_click_on_Add_button_from_Add_Staff_dialog_should_Add_Active_Staff_into_list(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkTesterRole()
        logger.info("User should be able to check on role")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")


    def test_11133_Enter_valid_data_and_check_Guest_User_Role_click_on_Add_button_from_Add_Staff_dialog_should_Add_Active_Staff_into_list(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkGuestUserRole()
        logger.info("User should be able to check on role")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")


    def test_11134_Enter_valid_data_and_check_Manager_Role_click_on_Add_button_from_Add_Staff_dialog_should_Add_Active_Staff_into_list(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkManagerRole()
        logger.info("User should be able to check on role")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")

    #@pytest.mark.regression
    def test_10962_Enter_valid_data_click_on_Cancel_button_from_Add_Staff_dialog_should_closes_the_Add_Staff_dialog(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkTesterRole()
        logger.info("User should be able to check on role")

        logger.info("Click on Cancel button")
        time.sleep(1)
        self.SP.clickOnCancelButton()
        self.driver.close()
        logger.info("User should be able to click on Cancel button and Add Staff dialog should be closed")

    
    def test_10965_Click_on_Cancel_button_from_Add_Staff_dialog_without_filling_any_data_should_closes_the_Add_Staff_dialog(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        
        logger.info("Click on Cancel button")
        time.sleep(1)
        self.SP.clickOnCancelButton()
        self.driver.close()
        logger.info("User should be able to click on Cancel button and Add Staff dialog should be closed")

    def test_10956_Add_Admin_and_Active_Staff_from_Add_Staff_dialog_should_Add_Admin_and_Active_Staff_into_the_Staff_list(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on Tester Role")
        time.sleep(1)
        self.SP.checkTesterRole()
        logger.info("User should be able to check on role")

        logger.info("Tick on Admin checkbox")
        time.sleep(1)
        self.SP.checkOnAdmin()
        logger.info("User should be able to click on Admin checkbox")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")

    #@pytest.mark.regression
    def test_10966_Add_active_Staff_user_by_selecting_multiple_roles_should_Add_active_Staff_user_with_multiple_roles(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        #self.SP.fillStaffDetails(fullname,mobilenumber,email, pannumber)
        logger.info("Tick on multiple Roles")
        time.sleep(1)
        self.SP.checkTesterRole()
        self.SP.checkGuestUserRole()
        self.SP.checkManagerRole()
        logger.info("User should be able to tick on multiple roles")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")
    
    @pytest.mark.regression
    def test_10967_Add_admin_and_active_Staff_user_by_selecting_multiple_roles_should_Add_admin_and_active_Staff_user_with_multiple_roles(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        logger.info("Tick on multiple Roles")
        time.sleep(1)
        self.SP.checkTesterRole()
        self.SP.checkGuestUserRole()
        self.SP.checkManagerRole()
        logger.info("User should be able to tick on multiple roles")

        logger.info("Tick on Admin checkbox")
        time.sleep(1)
        self.SP.checkOnAdmin()
        logger.info("User should be able to click on Admin checkbox")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")

    def test_10968_Add_inactive_Staff_user_from_Add_Staff_dialog_should_add_inactive_Staff_user(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        
        self.driver.maximize_window()
        self.SL = StaffLogin(self.driver)
        self.SL.clickOnStaffOfDropdown()
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        time.sleep(3)      
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()      
        self.SP = StaffPage(self.driver)
        time.sleep(2)   
        logger.info("Click on Administration menu")   
        self.SP.clickOnAdministrationDropdown()
        logger.info("Click on Staff from Administration Dropdown")
        self.SP.clickOnStaff()
        logger.info("Click on Add Staff button)")
        time.sleep(3)      
        self.SP.clickOnAddStaffButton()
        logger.info("Add Staff dialog should be opened")
        logger.info("User is filling Add Staff details")
        logger.info("Enter Full Name (Mandatory Field)")
        time.sleep(3)      
        fullname = random_generator_fullname()
        self.SP.enterFullName(fullname)
        logger.info("Field should accept Full Name")

        logger.info("Enter Email (Mandatory Field)")
        email = random_generator_email() + '@viklele.com'
        self.SP.enterEmail(email)
        logger.info("Field should accept Email")

        logger.info("Enter Mobile Number (Mandatory Field)")
        mobno = random_generator_mobilenumber()
        self.SP.enterMobNoFromAddStaff(mobno)
        logger.info("Field should accept Mobile Number and Add button is enabled after filling mandatory fields")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.SP.enterPANNumber(pannumber)
        logger.info("Field should accept PAN Number")

        logger.info("Tick on any Role")
        time.sleep(1)
        self.SP.checkTesterRole()
        self.SP.checkGuestUserRole()
        self.SP.checkManagerRole()
        logger.info("User should be able to select any role")

        logger.info("Untick on Active checkbox")
        time.sleep(1)
        self.SP.uncheckOnActive()
        logger.info("User should be able to untick on Active checkbox")

        logger.info("Click on Add button")
        time.sleep(1)
        self.SP.clickOnAddButtonFromStaffDialog()
        self.driver.close()
        logger.info("Success Message should be displayed and Add Staff dialog is closed and Added Staff user should be displayed into Staff list")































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