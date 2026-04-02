import random
import string
import time
from venv import logger
import pytest
from selenium.webdriver.common.by import By
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.KYCDocument import KYCDocumentPage
from pages.IndividualAssociate.IndividualAssociateRegistration.PANandProfileDetails import PANandProfileDetailsPage
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.readProperties import ReadConfig
from pages.IndividualAssociate.IndividualAssociateSignUp import IndividualAssociateSignUp
from selenium.webdriver.common.keys import Keys
import os
from utilities import XLUtils

class TestIARegPANandDetails:
    baseURL = ReadConfig.getApplicationUrl()
    otp = 12345

    @pytest.mark.regression
    def test_8661_Enter_data_in_fields_of_PAN_and_Profile_details_Step_of_Individual_Reg_fields_should_accept_the_data(self, setup):
          self.driver = setup
          self.driver.get(self.baseURL)

          logger.info("User is signing up as Individual Associate")
          self.IAR = IndividualAssociateSignUp(self.driver)
          #time.sleep(5)
          self.IAR.clickOnSignupLinktext()
          self.IAR.clickOnIndividualAssociateOption()
          logger.info("User is filling all the signup details")
          mobilenumber = random_generator_mobilenumber()
          emailaddress = random_generator_email() + '@viklele.com'
          #pannumber = random_generator_for_personal_pan()
          file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
          sheet = "Individual_pan_aadhaar_details"
          data = XLUtils.get_unused_row_as_dict(file_path, sheet)
          pannumber = data["pan"]
          self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
          time.sleep(2)
          logger.info("User is on PAN & Details page")

          self.panAndDetails = PANandProfileDetailsPage(self.driver)
          #self.panAndDetails.changeGivenName("Rashmi Sen")
          #self.driver.execute_script("windows.scrollBy(0, 500);")  # Scroll up
          #time.sleep(2)
          #self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
          '''self.panAndDetails.selectDateofAnniversary()
          time.sleep(2)
          body = self.driver.find_element(By.TAG_NAME, "body")
          body.send_keys(Keys.PAGE_DOWN)
          #time.sleep(2)
          self.panAndDetails.selectEducationalQualification()
          time.sleep(2)
          body = self.driver.find_element(By.TAG_NAME, "body")
          body.send_keys(Keys.PAGE_DOWN)
          time.sleep(2)

          self.panAndDetails.selectOccupation()
          time.sleep(2)
          self.panAndDetails.enterExperienceInYears("5")
          self.panAndDetails.clickOnContinueToKYCDoc()
          time.sleep(2)'''

          
          self.panAndDetails = PANandProfileDetailsPage(self.driver)
          logger.info("Filling PAN and Details page")
          self.panAndDetails.fillPanAndDetailsPage()
          time.sleep(3)
          actualPreviousPage = self.driver.find_element(By.XPATH, "//span[.=' » KYC Documents']").text
          expectedPreviousPage = "» KYC Documents"

          if(actualPreviousPage == expectedPreviousPage):
               print("User is navigated to previous page")
               self.driver.close()
               assert True
               logger.info("User is on " +actualPreviousPage+ "" )
               logger.info("Test Case Passed")
          else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_KYCDoc_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False

          
               
    @pytest.mark.smoke           
    def test_8652_Previous_and_Continue_button_click_on_Individual_Registration_Navigates_to_specific_step(self, setup):
          self.driver = setup
          self.driver.get(self.baseURL)

          logger.info("User is signing up as Individual Associate")
          self.IAR = IndividualAssociateSignUp(self.driver)
          #time.sleep(5)
          self.IAR.clickOnSignupLinktext()
          self.IAR.clickOnIndividualAssociateOption()
          logger.info("User is filling all the signup details")
          mobilenumber = random_generator_mobilenumber()
          emailaddress = random_generator_email() + '@viklele.com'
          #pannumber = random_generator_for_personal_pan()
          file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
          sheet = "Individual_pan_aadhaar_details"
          data = XLUtils.get_unused_row_as_dict(file_path, sheet)
          pannumber = data["pan"]
          self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
          time.sleep(2)
          logger.info("User is on PAN & Details page")

          self.panAndDetails = PANandProfileDetailsPage(self.driver)
          body = self.driver.find_element(By.TAG_NAME, "body")
          body.send_keys(Keys.PAGE_DOWN)

          try:
               self.panAndDetails.clickonOnPreviousButton()
               self.driver.close()
               assert False

          except Exception as e:
               print("Previous button is not avialble available")
               self.driver.close()
               assert True
               logger.info("Previous button is not available on this page")
         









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