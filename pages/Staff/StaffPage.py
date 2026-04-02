import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait



from SPEEDAutomation.pages.Base import BasePage


class StaffPage(BasePage):
    #Staff Page
    '''button_staff = (By.XPATH, "//button[text()=' Staff ']")
    textbox_mobileNumberStaff = (By.XPATH,"//input[@type='text']")
    button_SendOTP = (By.XPATH, "//span[text()=' Send OTP ']")
    textbox_otpFieldStaff = (By.XPATH,"//input[@placeholder='Enter OTP']")
    button_login = (By.XPATH,"//span[text() =' Login ']")
    dropdown_welcome = (By.XPATH, "(//mat-icon[text()='expand_more'])[3]")
    dropdownvalue_Logout = (By.XPATH, "//span[text()='Log Out']")'''
    dropdown_Administration = (By.XPATH, " //span[text()=' Administration ']")
    dropdownValue_Staff = (By.XPATH, "//span[text()='Staff']")
    button_AddStaff = (By.ID, "addStaffButton")
    textbox_FullName =(By.ID, "inputFullName")
    textbox_Email = (By.ID, "inputEmail")
    textbox_MobileNumber = (By.ID, "inputMobile")
    textbox_PANnumber = (By.ID, "inputPan")
    checkbox_role_tester = (By.ID, "roleCheckbox-2ddef68b-cbd0-41a2-85bb-49a3bda34e7d")
    checkbox_role_guestuser =(By.ID, "roleCheckbox-5c0f22c3-14ce-41db-80af-6d0933f97359")
    checkbox_role_manager =(By.ID, "roleCheckbox-022e15f3-70b5-4521-9961-9c536e21eb7f")
    checkbox_Admin = (By.ID, "checkboxAdmin")
    checkbox_Active = (By.ID, "checkboxActive")
    button_Add =(By.ID, "saveButton")
    button_Cancel = (By.ID, "inputPan")




    def clickOnStaffOfDropdown(self):

        self.click(self.button_staff)

    def enterMobilenumber(self, mobileNumberStaff):
        
        self.send_keys(self.textbox_mobileNumberStaff, mobileNumberStaff)
        

    def clickOnSendOTPButton(self):
        #self.driver.find_element(By.XPATH, self.button_SendOTP_xpath).click()
        self.click(self.button_SendOTP)


    def enterOTP(self, otp):
        #self.driver.find_element(By.XPATH, self.textbox_otpfield_xpath).send_keys(otp)

        '''otp_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.textbox_otpfield_xpath)))
        otp_input.clear()
        otp_input.send_keys(otp)'''
        self.send_keys(self.textbox_otpFieldStaff, otp)

    def clickOnLoginButton(self):
        #self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_login_xpath))).click()
        self.click(self.button_login)


    def clickOnLogout(self):
        self.click(self.dropdown_welcome)
        self.click(self.dropdownvalue_Logout)

    def clickOnAdministrationDropdown(self):

        self.click(self.dropdown_Administration) 

    def clickOnStaff(self):

        self.click(self.dropdownValue_Staff)

    def clickOnAdministrationDropdown(self):

        self.click(self.dropdown_Administration)

    def clickOnStaff(self):
        self.click(self.dropdownValue_Staff)

    def clickOnAddStaffButton(self):
        '''WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@id='addStaffButton']")))'''
        self.click(self.button_AddStaff)

    def enterFullName(self, fullname):
        
        self.send_keys(self.textbox_FullName, fullname)  

    def enterEmail(self, email):
        self.send_keys(self.textbox_Email, email)  


    def enterPANNumber(self, pannumber):
        self.send_keys(self.textbox_PANnumber, pannumber)  

    def enterMobNoFromAddStaff(self, mobno):
        self.send_keys(self.textbox_MobileNumber, mobno)
   
                        
    '''def fillStaffDetails(self,fullname, mobilenumber, email, pannumber):
        self.enterFullName(fullname)
        self.enterMobilenumber(mobilenumber)
        self.enterEmail(email)
        self.enterPANNumber(pannumber)
        self.clickOnSendOTPButton()
        time.sleep(2)'''
    

    def checkTesterRole(self):
        self.click(self.checkbox_role_tester)

    def checkGuestUserRole(self):
        self.click(self.checkbox_role_guestuser)

    def checkManagerRole(self):
        self.click(self.checkbox_role_manager)

    def checkOnActive(self):
        self.click(self.checkbox_Active)

    def uncheckOnActive(self):
        self.click(self.checkbox_Active)

    def checkOnAdmin(self):
        self.click(self.checkbox_Admin)


    def clickOnAddButtonFromStaffDialog(self):
        self.click(self.button_Add)

    def clickOnCancelButton(self):
        self.click(self.button_Cancel)
