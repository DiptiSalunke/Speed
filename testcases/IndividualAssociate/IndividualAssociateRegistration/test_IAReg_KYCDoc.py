import os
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

class TestIARegKYCDoc:
       baseURL = ReadConfig.getApplicationUrl()
       mobilenumber = 9999999999
       otp = 12345
       file_path = r"C:\src\issues.pdf"
       pan_card = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
       aadhaar_card = r"C:/Src/Speed/speed/SPEEDAutomation/Aadhaar_Card.pdf"
       incorrect_file_path = r"C:\Users\Priya Soni\OneDrive\Desktop\AutoLicense.txt"

       @pytest.mark.regression
       def test_8665_Upload_click_in_KYC_Documents_Step_on_Individual_Reg_takes_me_to_Successful_file_upload(self, setup):
           self.driver = setup
           self.driver.get(self.baseURL) 
           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           time.sleep(2)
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
           self.driver.implicitly_wait(5)

           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           actualPreviousPage = self.driver.find_element(By.XPATH, "//span[. = ' » Bank Documents']").text
           expectedPreviousPage = "» Bank Documents"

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

          
     
       @pytest.mark.sanity
       def test_8652_Previous_and_Continue_button_click_on_Individual_Registration_Navigates_to_specific_step(self, setup):

           self.driver = setup
           self.driver.get(self.baseURL) 
           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           #time.sleep(3)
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
           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)
           logger.info("Try to navigate on Previous button of bank Documents step")
           time.sleep(2)
           self.kycDoc.clickOnPreviousBankDocumentsStepButton()

           actualPreviousPage = self.driver.find_element(By.XPATH, "//span[. = ' » KYC Documents']").text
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