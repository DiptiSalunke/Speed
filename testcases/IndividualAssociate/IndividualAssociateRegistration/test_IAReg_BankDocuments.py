import random
import string
import time
from venv import logger
import pytest
from selenium.webdriver.common.by import By
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.BankDocument import BankDocumentPage
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.KYCDocument import KYCDocumentPage
from pages.IndividualAssociate.IndividualAssociateRegistration.PANandProfileDetails import PANandProfileDetailsPage
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.TermsAndConditions import TermsAndConditionsPage
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.readProperties import ReadConfig
from pages.IndividualAssociate.IndividualAssociateSignUp import IndividualAssociateSignUp
from selenium.webdriver.common.keys import Keys
import os
from utilities import XLUtils

class TestIARegBankDoc:
    baseURL = ReadConfig.getApplicationUrl()
    mobilenumber = 9999999999
    otp = 12345
    #file_path = r"C:\src\issues.pdf"
    pan_card = r"C:\Src\Speed\speed\SPEEDAutomation/PAN_Card.pdf"
    aadhaar_card = r"C:\Src\Speed\speed\SPEEDAutomation\Aadhaar_Card.pdf"
    bank_statement1 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_1.pdf"
    bank_statement2 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_2.pdf"


    @pytest.mark.regression
    def test_8669_Upload_click_in_Bank_Documents_Step_on_Individual_Reg_give_access_to_upload_documents(self, setup):
           self.driver = setup
           self.driver.get(self.baseURL) 

           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           time.sleep(5)
           self.IAR.clickOnSignupLinktext()
           self.IAR.clickOnIndividualAssociateOption()
           logger.info("User is filling all the signup details")
           mobilenumber = random_generator_mobilenumber()
           emailaddress = random_generator_email() + '@viklele.com'
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()
           

           time.sleep(2)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC Documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Try to Upload multiple Bank Statements by clicking on Upload button")
           self.bankDoc.uploadBankDocuments(self.bank_statement1)
           #time.sleep(2)
           #self.bankDoc.uploadBankDocuments(self.file_path)
           logger.info("User should be able to upload Bank Statement")
           time.sleep(2)
           body = self.driver.find_element(By.TAG_NAME, "body")
           body.send_keys(Keys.PAGE_DOWN)
           logger.info("Click on 'Continue to Terms and Conditions' button")
           time.sleep(2)
           
           self.bankDoc.clickOnContinueToTermsAndConditions()
           logger.info("User should be able to click 'Continue to Terms and Conditions' button and redirect to the Terms and Conditions Step")
           time.sleep(2)

           actualNextPage = self.driver.find_element(By.XPATH, "//span[. = ' » Terms & Conditions']").text

           expectedNextPage = "» Terms & Conditions"

           if(actualNextPage == expectedNextPage):
               print("User is on Terms and Conditions page of Individual Associate Registration")
               self.driver.close()
               assert True
               logger.info("User is on " +actualNextPage+ " page")
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_BankDoc_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False

    @pytest.mark.sanity
    def test_8671_Upload_multiple_Bank_Statements_on_Bank_Documents_step_of_Individual_Reg_takes_me_to_Successful_files_upload(self, setup):
           self.driver = setup
           self.driver.get(self.baseURL) 

           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           time.sleep(5)
           self.IAR.clickOnSignupLinktext()
           self.IAR.clickOnIndividualAssociateOption()
           logger.info("User is filling all the signup details")
           mobilenumber = random_generator_mobilenumber()
           emailaddress = random_generator_email() + '@viklele.com'
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()
           

           time.sleep(2)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC Documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Try to Upload multiple Bank Statements by clicking on Upload button")
           self.bankDoc.uploadBankDocuments(self.bank_statement1)

           time.sleep(2)
           self.bankDoc.uploadBankDocuments(self.bank_statement2)

           logger.info("User should be able to upload multiple Bank Statements")
           time.sleep(2)
           logger.info("User should be able to upload multiple Bank Statements")
           
           body = self.driver.find_element(By.TAG_NAME, "body")
           body.send_keys(Keys.PAGE_DOWN)
           logger.info("Click on 'Continue to Terms and Conditions' button")
           time.sleep(2)
           
           self.bankDoc.clickOnContinueToTermsAndConditions()
           logger.info("User should be able to click 'Continue to Terms and Conditions' button and redirect to the Terms and Conditions Step")
           time.sleep(2)

           actualNextPage = self.driver.find_element(By.XPATH, "//span[.=' » Terms & Conditions']").text

           expectedNextPage = "» Terms & Conditions"

           if(actualNextPage == expectedNextPage):
               print("User is on Terms and Conditions page of Individual Associate Registration")
               self.driver.close()
               assert True
               logger.info("User is on " +actualNextPage+ " page")
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_BankDoc_src.png")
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
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")
           
           
           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()
           #logger.info("Clicking on KYC Documents step from stepper")
           #self.panAndDetails.clickOnKYCDocumentStepper()

           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC Documents")
           time.sleep(2)

           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)
           time.sleep(2)
           #logger.info("Clicking on Bank Documents step from stepper")
           #self.kycDoc.clickOnBankDocumentsStepper()
           time.sleep(3)
           logger.info("Try to navigate Previous and Continue by given steps from Stepper")
           
           logger.info("User is on Bank Documents page")
           self.bankDoc = BankDocumentPage(self.driver)
           body = self.driver.find_element(By.TAG_NAME, "body")
           body.send_keys(Keys.PAGE_DOWN)
           time.sleep(2)
           logger.info("Try to navigate on Previous page")
           self.bankDoc.clickOnPreviousBankDocumentsButton()
           time.sleep(3)
           logger.info("User should be able to navigate to Previous page")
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


    def test_10107_Logout_click_on_mid_of_individual_registration_get_Logged_out(self, setup):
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
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")
           
           
           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()
           #logger.info("Clicking on KYC Documents step from stepper")
           #self.panAndDetails.clickOnKYCDocumentStepper()

           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC Documents")
           time.sleep(2)

           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)
           time.sleep(2)
           #logger.info("Clicking on Bank Documents step from stepper")
           #self.kycDoc.clickOnBankDocumentsStepper()
           time.sleep(3)
           logger.info("Try to navigate Previous and Continue by given steps from Stepper")
           
           self.termsConditions = TermsAndConditionsPage(self.driver)
           self.termsConditions.clickOnLogoutButton()
           self.driver.close()


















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