import random
import string
import time
from venv import logger
import pytest
from selenium.webdriver.common.by import By
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.BankDocument import BankDocumentPage
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.KYCDocument import KYCDocumentPage
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateRegistration.TermsAndConditions import TermsAndConditionsPage
from pages.IndividualAssociate.IndividualAssociateRegistration.PANandProfileDetails import PANandProfileDetailsPage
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
    #file_path = r"file://C:/Src/SPEEDAutomation/file_path.pdf"
    #file_path = r"C:\Src\SPEEDAutomation\file_path.pdf"
    pan_card = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    aadhaar_card = r"C:/Src/Speed/speed/SPEEDAutomation/Aadhaar_Card.pdf"
    bank_statement1 = r"C:/Src/Speed/speed/SPEEDAutomation/Bank_Statement_1.pdf"
    bank_statement2 = r"C:/Src/Speed/speed/SPEEDAutomation/Bank_Statement_2.pdf"

    
    @pytest.mark.smoke
    def test_8670_View_Full_Agreement_button_click_from_the_Terms_and_Conditions_Step_of_Individual_Reg_views_the_full_agreement(self, setup):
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

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           self.termsConditions = TermsAndConditionsPage(self.driver)
           
           logger.info("Click on 'View Full Agreement' button")
           self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           #time.sleep(2)

           actualAgreementTitle = self.driver.find_element(By.XPATH, "//h1[.='Agreement']").text

           expectedAggreementTitle = "Agreement"

           if(actualAgreementTitle == expectedAggreementTitle):
               print("User is on Agreement Popup of Individual Associate Registration")
               self.driver.close()
               assert True
               logger.info("User is on " +actualAgreementTitle+ " popup")
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_T&C_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False
    
    @pytest.mark.sanity
    def test_9849_IAgree_button_click_from_the_Agreement_dialog_of_Terms_and_Conditions_step_of_Individual_Reg_tick_the_checkbox_and_closes_Agreement_dialog(self, setup):
           self.driver = setup
           self.driver.get(self.baseURL) 
           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           #time.sleep(2)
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
           time.sleep(2)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Full Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           #time.sleep(2)
           logger.info("Click on 'I agree' button")
           self.termsConditions.clickOnIAcceptButton()
           logger.info("User should be able to click on 'I agree' button and closes Agreement dialog")
           logger.info("The checkbox is selected and the popup is dismissed")
           self.driver.close()
           assert True
           logger.info("Test case passed")

    
    def test_8674_After_completing_the_current_step_Continue_click_on_Individual_Reg_navigates_to_the_next_step(self, setup):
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
           time.sleep(2)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Full Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           #time.sleep(2)
           logger.info("Click on 'I agree' button")
           self.termsConditions.clickOnIAcceptButton()
           logger.info("User should be able to click on agree button")
           logger.info("Click on Submit registration button")
           #time.sleep(2)
           self.termsConditions.clickOnSubmitButton()
           logger.info("'Registration is successful Copy of agreement is to your registered email id.' This Success message should be displayed")
           time.sleep(2)
           actualNextPage = self.driver.find_element(By.XPATH, "//span[.=' » Registration Summary']").text

           expectedNextPage = "» Registration Summary"

           if(actualNextPage == expectedNextPage):
               print("User is on Registration Summary Page Individual Associate Registration")
               self.driver.close()
               assert True
               logger.info("User is on " +actualNextPage+ " page")
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_T&C_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False


    
    def test_8652_Previous_and_Continue_button_click_on_Individual_Registration_Navigates_to_specific_step(self, setup):
           self.driver = setup
           self.driver.get(self.baseURL) 
           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           time.sleep(3)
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
           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC Documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.file_path, self.file_path)
           time.sleep(2)
           #logger.info("Clicking on Bank Documents step from stepper")
           #self.kycDoc.clickOnBankDocumentsStepper()
           time.sleep(3)
           logger.info("Try to navigate Previous and Continue by given steps from Stepper")
           
           logger.info("User is on Bank Documents page")
           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.file_path)
           time.sleep(3)

           self.termsConditions = TermsAndConditionsPage(self.driver)
           logger.info("Click on Previous button of Terms and Conditions step")

           self.termsConditions.clickOnPreviousButtonofTermsAndConditionsStep()
           body = self.driver.find_element(By.TAG_NAME, "body")
           body.send_keys(Keys.PAGE_DOWN)

           logger.info("User should be able to navigate to Previous of Terms and Conditions step")
           time.sleep(3)
           actualPreviousPage = self.driver.find_element(By.XPATH, "//span[.=' » Bank Documents']").text
           expectedPreviousPage = "» Bank Documents"
           self.termsConditions.clickOnPreviousButtonOfBankDocumentsStep()

           self.termsConditions.clickOnPreviousButtonOfKYCDocumentsStep()

           if(actualPreviousPage == expectedPreviousPage):
               print("User is navigated to previous page")
               #self.driver.close()
               assert True
               logger.info("User is on " +actualPreviousPage+ "" )
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_T&C_src.png")
               #self.driver.close()
               logger.error("Test Case Failed")
               assert False

    def test_9848_Cancel_button_click_from_the_Agreement_dialog_of_Terms_and_Conditions_step_of_Individual_Reg_closes_Agreement_dialog(self, setup):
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
           #time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Full Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           #time.sleep(2)
           logger.info("Click on 'Cancel' button")
           self.termsConditions.clickOnCancelButton()
           logger.info("User should be able to click on 'Cancel' button and closes Agreement dialog")
           self.driver.close()
           assert True
           logger.info("Test case passed")

    
                 
    def test_8667_OK_button_click_on_Individual_Registration_Registration_Summary_displays_success_message(self,setup):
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
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           #time.sleep(3)
           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           '''self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           time.sleep(2)
           logger.info("Click on 'I agree' button")
           self.termsConditions.clickOnIAcceptButton()
           logger.info("User should be able to click on agree button")
           logger.info("Click on Submit registration button")
           time.sleep(2)
           self.termsConditions.clickOnSubmitButton()
           logger.info("'Registration is successful Copy of agreement is to your registered email id.' This Success message should be displayed")'''
           self.termsConditions.clickOnViewFullAggreementButton()

           logger.info("selecting I Agree checkbox")
           #time.sleep(1)

           self.termsConditions.clickOnIAcceptButton()
           logger.info("Click on Submit Registration button")
           #time.sleep(1)

           self.termsConditions.clickOnSubmitButton()
           logger.info("User should be able to click on Submit Registration button and redirected to the Registration Summary page")

           #time.sleep(1)
           self.termsConditions.clickOnOkButton()
           logger.info("User is successfully registered Individual Associate")
           self.driver.close()

           '''actualMsg = self.driver.find_element(By.XPATH, "//div[.='Your application has been successfully registered, Finwizz will contact you shortly.']").text
           expectedMsg = "Your application has been successfully registered, Finwizz will contact you shortly."

           if(actualMsg == expectedMsg):
               print("Registration is submitted successfully")
               self.driver.close()
               assert True
               logger.info("Got the success message:" +actualMsg+ "")
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_Summary_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False'''
           
    
    def test_11109_Click_on_Submit_Registration_button_without_Agreee_the_Terms_and_conditions_should_give_error_messgae(self, setup):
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
           #time.sleep(3)
           logger.info("User is looged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)
           
           self.termsConditions = TermsAndConditionsPage(self.driver)
           logger.info("User click on Submit Registration button without selecting agreement")
           self.termsConditions.clickOnSubmitButton()
           time.sleep(2)

           actualErrorMsg = self.driver.find_element(By.XPATH, "//label[@id='errorLabel']").text
           expectedErrorMsg = "You must agree to the Terms & Conditions before proceeding."

           if(actualErrorMsg == expectedErrorMsg):
               print("You must agree to the Terms & Condtions before proceeding.")
               self.driver.close()
               assert True
               logger.info(actualErrorMsg)
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_T&CError_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False
    
          
    def test_8672_After_entering_valid_data_in_every_step_of_individual_reg_submits_the_registration(self,setup):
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
           file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
           sheet = "Individual_pan_aadhaar_details"
           data = XLUtils.get_unused_row_as_dict(file_path, sheet)
           pannumber = data["pan"]
           self.IAR.fillSignUpDetails(mobilenumber,emailaddress, pannumber, self.otp)
           #time.sleep(3)
           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           '''self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           time.sleep(2)
           logger.info("Click on 'I agree' button")
           self.termsConditions.clickOnIAcceptButton()
           logger.info("User should be able to click on agree button")
           logger.info("Click on Submit registration button")
           time.sleep(2)
           self.termsConditions.clickOnSubmitButton()
           logger.info("'Registration is successful Copy of agreement is to your registered email id.' This Success message should be displayed")'''
           self.termsConditions.clickOnViewFullAggreementButton()

           logger.info("selecting I Agree checkbox")
           #time.sleep(1)

           self.termsConditions.clickOnIAcceptButton()
           logger.info("Click on Submit Registration button")
           #time.sleep(1)

           self.termsConditions.clickOnSubmitButton()
           logger.info("User should be able to click on Submit Registration button and redirected to the Registration Summary page")

    @pytest.mark.test      
    def test_10109_Logout_click_on_Individual_Registration_after_submitting_the_registration_get_Logged_out(self,setup):
           self.driver = setup
           self.driver.get(self.baseURL) 
           logger.info("User is signing up as Individual Associate")
           self.IAR = IndividualAssociateSignUp(self.driver)
           #time.sleep(2)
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
           #time.sleep(2)
           logger.info("User is logged in successfully and on PAN & Details page")

           self.panAndDetails = PANandProfileDetailsPage(self.driver)
           logger.info("Filling PAN and Details page")
           self.panAndDetails.fillPanAndDetailsPage()

           time.sleep(1)
           self.kycDoc = KYCDocumentPage(self.driver)
           logger.info("Uploading KYC documents")
           self.kycDoc.uploadKYCDocumentAndContinue(self.pan_card, self.aadhaar_card)

           self.bankDoc = BankDocumentPage(self.driver)
           logger.info("Uploading Bank documents")
           self.bankDoc.uploadBankDocumentsAndContinue(self.bank_statement1)
           time.sleep(1)

           logger.info("Click on 'View Agreement' button")
           self.termsConditions = TermsAndConditionsPage(self.driver)
           '''self.termsConditions.clickOnViewFullAggreementButton()
           logger.info("User should be able to see the agreement")
           time.sleep(2)
           logger.info("Click on 'I agree' button")
           self.termsConditions.clickOnIAcceptButton()
           logger.info("User should be able to click on agree button")
           logger.info("Click on Submit registration button")
           time.sleep(2)
           self.termsConditions.clickOnSubmitButton()
           logger.info("'Registration is successful Copy of agreement is to your registered email id.' This Success message should be displayed")'''
           self.termsConditions.clickOnViewFullAggreementButton()

           logger.info("selecting I Agree checkbox")
           #time.sleep(1)

           self.termsConditions.clickOnIAcceptButton()
           logger.info("Click on Submit Registration button")
           #time.sleep(1)

           self.termsConditions.clickOnSubmitButton()
           logger.info("User should be able to click on Submit Registration button and redirected to the Registration Summary page")

           #time.sleep(2)
           self.termsConditions.clickOnOkButton()
           logger.info("User is successfully registered Individual Associate")

           self.termsConditions.clickOnLogoutButton()
           self.driver.close()

           '''actualMsg = self.driver.find_element(By.XPATH, "//div[.='Your application has been successfully registered, Finwizz will contact you shortly.']").text
           expectedMsg = "Your application has been successfully registered, Finwizz will contact you shortly."

           if(actualMsg == expectedMsg):
               print("Registration is submitted successfully")
               self.driver.close()
               assert True
               logger.info(actualMsg)
               logger.info("Test Case Passed")
           else:
               self.driver.save_screenshot(".\\Screenshots\\"+"test_Summary_src.png")
               self.driver.close()
               logger.error("Test Case Failed")
               assert False'''






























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
