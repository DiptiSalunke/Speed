import email
from fileinput import filename
import random
import string
import time
from venv import logger
import pytest
from selenium.webdriver.common.by import By

#from SPEEDAutomation.pages.DSAAssociate import DSAAssociateSignup
from utilities import XLUtils
from utilities.XLUtils import readData
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration import BuisnessDetails
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration import AddressDetails
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration.AddressDetails import AddressDetails
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration.KYCDocument import KYCDocumentpage
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration.BankDocument import BankDocumentPage
from pages.DSAAssociate.DSAAssociateRegistration.BuisnessDetails import BuisnessDetails
from pages.DSAAssociate.DSAAssociateRegistration.ProprietorDetails import ProprietorDetailsPage
from pages.DSAAssociate.DSAAssociateRegistration.TermsAndCondition import TermsAndConditionsPage

from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.readProperties import ReadConfig
from pages.DSAAssociate.DSAAssociateSignup import DSAAssociateSignup
from selenium.webdriver.common.keys import Keys

class TestDSARegAdressDoc:
    baseURL = ReadConfig.getApplicationUrl()
    mobilenumber = 9999999999
    otp = 12345
    
    kyc_file_path = r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    addressproof_file_path= r"C:/Users/Vidya Rathod/Downloads/sample-2.pdf"
    proofof_existence_file_path= r"C:/Users/Vidya Rathod/Downloads/SAMPLE.pdf"
   # xlfile_path=r"C:/Users/Vidya Rathod/Downloads/Individual_pan_aadhaar_details (2)(in).xlsx"
    bank_statement_file_path1= r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    bank_statement_file_path2= r"C:/Users/Vidya Rathod/Downloads/Individual_pan_aadhaar_details 1.pdf"
    bank_statement_file_path3= r"C:/Users/Vidya Rathod/Downloads/sample-pdf-file.pdf"

   
   


    @pytest.mark.test 
    def test_10110_OK_button_click_on_DSARegistration(self,setup):
       self.driver = setup
       self.driver.get(self.baseURL) 
       logger.info("User is signing up as DSA Associate")
       self.IAR = DSAAssociateSignup(self.driver) 
       time.sleep(3)
       self.IAR.clickOnSignupLinktext()
       self.IAR.clickOnAssociateOption()
       logger.info("User is filling all the signup details")
       fullname="vidyarathod"
       xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
       
       
       mobilenumber = random_generator_mobilenumber()
       emailaddress = random_generator_email() + '@viklele.com'
       pan_number = readData(xlfile_path,  "individualpanlist", 9, 4)
       aadhar_number = readData(xlfile_path,  "individualpanlist", 9, 5)
       #pannumber = random_generator_for_personal_pan()
       self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
       logger.info("User is logged in successfully and on PAN & Details page")

       
       self.Buisnessdetails=BuisnessDetails(self.driver)
       logger.info("Filling Buisness Details page") 
       self.Buisnessdetails.IncorporationDate()
       time.sleep(2)
       logger.info("filling team size")
       self.Buisnessdetails.TeamsizeSelection()
       time.sleep(2)

       self.Addressdetails=AddressDetails(self.driver)
       logger.info("filling address Details page")
       self.Addressdetails.SameAsRegisteadress()

       time.sleep(2)
       self.kycDoc = KYCDocumentpage(self.driver)
       logger.info("Uploading KYC documents")
       self.kycDoc.KYCDocumentupload(self.kyc_file_path)
       time.sleep(2)

       self.addressDoc=KYCDocumentpage(self.driver)
       logger.info("uploading addressproof documents")
       self.addressDoc.AddressProofupload(self.addressproof_file_path)

       self.proofofexistencedoc=KYCDocumentpage(self.driver)
       logger.info("uploading proofofexistence document")
       self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
       time.sleep(2)

       self.proprietorDetails=ProprietorDetailsPage(self.driver)
       logger.info("filling proprietor details page")
       
       self.proprietorDetails.EnterAadharnumber(aadhar_number)

       self.proprietorDetails=ProprietorDetailsPage(self.driver)
       logger.info("filling Marital Status")
       designationname="qa"
       self.proprietorDetails.MaritalStatusSelection()
       self.proprietorDetails.EnterDesignation(designationname)
       time.sleep(1)


       self.BankDocument=BankDocumentPage(self.driver)
       logger.info("uploading bank document")
       self.BankDocument.BankDocumentUpload(self.bank_statement_file_path1) 


       time.sleep(1)
       self.TermsandConditions=TermsAndConditionsPage(self.driver)
       logger.info("Click on view aggrement button ")
       self.TermsandConditions.clickOnViewFullAggreementButton()
       self.TermsandConditions.clickOnIAcceptButton()
       time.sleep(1)
       self.TermsandConditions.SubmittRegistration()
       logger.info("Submitt the registration")
       time.sleep(5)
       self.TermsandConditions.Clickonokbutton()
       logger.info("Complete the DSA Registration")

    


    
    def test_10825_click_oncancel_button_close_agreement_dialog(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(3)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pannumber = random_generator_for_personal_pan()
         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pannumber,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
       
         self.Buisnessdetails.TeamsizeSelection()
         time.sleep(2)

         self.Addressdetails=AddressDetails(self.driver)
         logger.info("filling address Details page")
         self.Addressdetails.SameAsRegisteadress()

         time.sleep(2)
         self.kycDoc = KYCDocumentpage(self.driver)
         logger.info("Uploading KYC documents")
         self.kycDoc.KYCDocumentupload(self.kyc_file_path)
         time.sleep(2)

         self.addressDoc=KYCDocumentpage(self.driver)
         logger.info("uploading addressproof documents")
         self.addressDoc.AddressProofupload(self.addressproof_file_path)

         self.proofofexistencedoc=KYCDocumentpage(self.driver)
         logger.info("uploading proofofexistence document")
         self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
         time.sleep(2)

         self.proprietorDetails=ProprietorDetailsPage(self.driver)
         logger.info("filling proprietor details page")
         aadharnumber="123456789098"
         self.proprietorDetails.EnterAadharnumber(aadharnumber)

         self.proprietorDetails=ProprietorDetailsPage(self.driver)
         logger.info("filling Marital Status")
         designationname="qa"
         self.proprietorDetails.MaritalStatusSelection()
         self.proprietorDetails.EnterDesignation(designationname)
         time.sleep(1)


         self.BankDocument=BankDocumentPage(self.driver)
         logger.info("uploading bank document")
         self.BankDocument.BankDocumentUpload(self.bank_statement_file_path1) 


         time.sleep(1)
         self.TermsandConditions=TermsAndConditionsPage(self.driver)
         logger.info("Click on view aggrement button ")
         self.TermsandConditions.clickOnViewFullAggreementButton()
         self.TermsandConditions.Clickoncancelbutton()


    def test_10824_click_onI_accept_button_close_agreement_dialog_tickthe_checkbox(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(3)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pannumber = random_generator_for_personal_pan()
         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pannumber,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
       
         self.Buisnessdetails.TeamsizeSelection()
         time.sleep(2)

         self.Addressdetails=AddressDetails(self.driver)
         logger.info("filling address Details page")
         self.Addressdetails.SameAsRegisteadress()

         time.sleep(2)
         self.kycDoc = KYCDocumentpage(self.driver)
         logger.info("Uploading KYC documents")
         self.kycDoc.KYCDocumentupload(self.kyc_file_path)
         time.sleep(2)

         self.addressDoc=KYCDocumentpage(self.driver)
         logger.info("uploading addressproof documents")
         self.addressDoc.AddressProofupload(self.addressproof_file_path)

         self.proofofexistencedoc=KYCDocumentpage(self.driver)
         logger.info("uploading proofofexistence document")
         self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
         time.sleep(2)

         self.proprietorDetails=ProprietorDetailsPage(self.driver)
         logger.info("filling proprietor details page")
         aadharnumber="123456789098"
         self.proprietorDetails.EnterAadharnumber(aadharnumber)

         self.proprietorDetails=ProprietorDetailsPage(self.driver)
         logger.info("filling Marital Status")
         designationname="qa"
         self.proprietorDetails.MaritalStatusSelection()
         self.proprietorDetails.EnterDesignation(designationname)
         time.sleep(1)


         self.BankDocument=BankDocumentPage(self.driver)
         logger.info("uploading bank document")
         self.BankDocument.BankDocumentUpload(self.bank_statement_file_path1) 


         time.sleep(1)
         self.TermsandConditions=TermsAndConditionsPage(self.driver)
         logger.info("Click on view aggrement button ")
         self.TermsandConditions.clickOnViewFullAggreementButton()


    
    def test_10183_upload_multiplebank_statements_on_bankdocuments_successfully_uploaded(self,setup):
       self.driver = setup
       self.driver.get(self.baseURL) 
       logger.info("User is signing up as DSA Associate")
       self.IAR = DSAAssociateSignup(self.driver) 
       time.sleep(3)
       self.IAR.clickOnSignupLinktext()
       self.IAR.clickOnAssociateOption()
       logger.info("User is filling all the signup details")
       fullname="vidyarathod"
       xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
       
       
       mobilenumber = random_generator_mobilenumber()
       emailaddress = random_generator_email() + '@viklele.com'
       pan_number = readData(xlfile_path,  "individualpanlist", 20, 4)
       aadhar_number = readData(xlfile_path,  "individualpanlist", 20, 5)
       #pannumber = random_generator_for_personal_pan()
       self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
       logger.info("User is logged in successfully and on PAN & Details page")

       
       self.Buisnessdetails=BuisnessDetails(self.driver)
       logger.info("Filling Buisness Details page") 
       self.Buisnessdetails.IncorporationDate()
       time.sleep(2)
       logger.info("filling team size")
       self.Buisnessdetails.TeamsizeSelection()
       time.sleep(2)

       self.Addressdetails=AddressDetails(self.driver)
       logger.info("filling address Details page")
       self.Addressdetails.SameAsRegisteadress()

       time.sleep(2)
       self.kycDoc = KYCDocumentpage(self.driver)
       logger.info("Uploading KYC documents")
       self.kycDoc.KYCDocumentupload(self.kyc_file_path)
       time.sleep(2)

       self.addressDoc=KYCDocumentpage(self.driver)
       logger.info("uploading addressproof documents")
       self.addressDoc.AddressProofupload(self.addressproof_file_path)

       self.proofofexistencedoc=KYCDocumentpage(self.driver)
       logger.info("uploading proofofexistence document")
       self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
       time.sleep(2)

       self.proprietorDetails=ProprietorDetailsPage(self.driver)
       logger.info("filling proprietor details page")
       
       self.proprietorDetails.EnterAadharnumber(aadhar_number)

       self.proprietorDetails=ProprietorDetailsPage(self.driver)
       logger.info("filling Marital Status")
       designationname="qa"
       self.proprietorDetails.MaritalStatusSelection()
       self.proprietorDetails.EnterDesignation(designationname)
       time.sleep(1)


       self.BankDocument=BankDocumentPage(self.driver)
       logger.info("uploading bank document")
       self.BankDocument.BankDocumentUpload(self.bank_statement_file_path1) 
       self.BankDocument.BankDocumentUpload(self.bank_statement_file_path2)
       self.BankDocument.BankDocumentUpload(self.bank_statement_file_path3)
         


      
    
         



         
      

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



     

     
       






   






