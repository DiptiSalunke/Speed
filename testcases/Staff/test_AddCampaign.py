import datetime
import random
import string
import subprocess
import sys
import time
from venv import logger
from selenium.webdriver.common.by import By
from SPEEDAutomation.pages.Staff.AddCampaign import AddCampaign
from SPEEDAutomation.pages.Staff.StaffLogin import StaffLogin
from SPEEDAutomation.testcases.Staff.test_LoginStaff import TestLoginStaff
from SPEEDAutomation.utilities.readProperties import ReadConfig
from pages.IndividualAssociate.IndividualAssociateLogin import IndividualAssociateLogin



class TestAddCampaign():
    baseURL = ReadConfig.getApplicationUrl()
    mobileNumberStaff = 9988776655
    otp = 12345
    


    def test_7960_To_verify_the_functionality_of_Save_button_of_the_Create_New_Campaign_Form_when_campaign_data_is_valid(self,setup):
        logger.info("Launching Browser")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
    
        self.SL = StaffLogin(self.driver)
        logger.info("Clicking On Staff Option")
        self.SL.clickOnStaffOfDropdown()

        logger.info("Logging in as staff user")
        self.SL.enterMobilenumber(self.mobileNumberStaff)
        self.SL.clickOnSendOTPButton()
        self.SL.enterOTP(self.otp)
        self.SL.clickOnLoginButton()
        time.sleep(3)
        logger.info("Visit the Campaign Management Page.")
        self.addcampaign = AddCampaign(self.driver)
        self.addcampaign.clickOnCampaignSubmenu()
        logger.info("User should be able to visit the Campaign Management Page.")
        time.sleep(2)
        logger.info("Click on the Create New Campaign button.")
        self.addcampaign.clickOnAddCampaignButton()
        time.sleep(2)
        logger.info("User should be able to click on the Create New Campaign button.")

        logger.info("Fill valid data in all fields.")
        campaignCode = "CAMP-"+random_generator_campaignCode()
        self.addcampaign.enterCampaignCode(campaignCode)

        self.addcampaign.enterDescription("This campaign is for promotions for new schemes")
        self.addcampaign.selectStartDate()
        time.sleep(3)
        self.addcampaign.selectEndDate()
        logger.info("User should enter valid data in all input fields.")
        logger.info("Click on the Save button.")
        self.addcampaign.wait_for_element_visible(self.addcampaign.button_add)
        self.addcampaign.clickOnAddButton()
        time.sleep(2)
        logger.info("User should be able to create New Campaign successfully if all data is valid.")
                    
                    
def random_generator_campaignCode(size=5, chars= string.digits):
    return ''.join(random.choice(chars) for x in range(size))