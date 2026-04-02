import email
from fileinput import filename
import random
import string
import time
from venv import logger
import pytest
from selenium.webdriver.common.by import By

#from SPEEDAutomation.pages.DSAAssociate import DSAAssociateSignup
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateRegistration.DirectorPartnerDetails import DirectorPartnerDetailsPage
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

class TestDSARegDirectorpartner:
    baseURL = ReadConfig.getApplicationUrl()
    mobilenumber = 9999999999
    otp = 12345

    pan_file_path = r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    kyc_file_path=r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    addressproof_file_path=r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    aadhar_file_path= r"C:/Users/Vidya Rathod/Downloads/sample-2.pdf"
    proofof_existence_file_path= r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"
    bank_statement_file_path1= r"C:/Users/Vidya Rathod/Downloads/sample-4 (1).pdf"

    
    def test_13151_OK_button_click_on_DSARegistrationwithcompany(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(1)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
         xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
         directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 275, 4)
         directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 275, 5)
         directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
         directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pan_number = readData(xlfile_pathcompany,  "companypan", 4716, 4)
        # aadhar_number = readData(xlfile_pathcompany,  "companypan", 1146, 5)

         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
         #time.sleep(2)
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
         #self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
         self.proofofexistencedoc.ProofofExistenceofDirectorpartner(self.proofof_existence_file_path)
         time.sleep(2)
         
         self.directorpartner=DirectorPartnerDetailsPage(self.driver)
         logger.info("add director partner")
         designationname="qa"
         shareholding="10"
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number1)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number1)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()
         #time.sleep(2)
         #self.directorpartner.scrollandclick()
         time.sleep(1)
         self.directorpartner.scroll_to_element(self.directorpartner.Continue_toBankDocumentbutton)
         time.sleep(4)
         self.directorpartner.clickoncontinuebutton()
         
         logger.info("click on continie button")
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


    
    def test_10680_Add_multiple_directorpartner_havingshareholding_sumgreaterthan100_displayerror_message(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(3)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
         xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
         directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 275, 4)
         directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 275, 5)
         directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
         directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pan_number = readData(xlfile_pathcompany,  "companypan", 4233, 4)

         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
         #time.sleep(2)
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
         #self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
         self.proofofexistencedoc.ProofofExistenceofDirectorpartner(self.proofof_existence_file_path)
         time.sleep(2)
         
         self.directorpartner=DirectorPartnerDetailsPage(self.driver)
         logger.info("add director partner")
         designationname="qa"
         shareholding="10"
         shareholding1="100"
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number1)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number1)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding1)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()
         time.sleep(3)
         actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
         expectedErrorMsg = "Shareholding can't exceed 100%"

         if(actualErrorMsg == expectedErrorMsg):
            print("Shareholding can't exceed 100%")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
         else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_Exceedshareholding_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False



    
    def test_10678_addmultiple_directorpartner_havingshareholding_sumcanbe_greaterthanequalto_DSAreg_takes_clickoncontinue(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(3)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
         xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
         directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 275, 4)
         directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 275, 5)
         directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
         directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pan_number = readData(xlfile_pathcompany,  "companypan", 4242, 4)

         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
         #time.sleep(2)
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
         #self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
         self.proofofexistencedoc.ProofofExistenceofDirectorpartner(self.proofof_existence_file_path)
         time.sleep(2)
         
         self.directorpartner=DirectorPartnerDetailsPage(self.driver)
         logger.info("add director partner")
         designationname="qa"
         shareholding="10"
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()
         self.directorpartner.ClickAdddirectorPartner()
         self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number1)
         time.sleep(1)
         self.directorpartner.pandocumentupload(self.pan_file_path)
         self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number1)
         self.directorpartner.aadharnumberupload(self.aadhar_file_path)
         time.sleep(2)
         self.directorpartner.Selectmaritalstatus()
         #time.sleep(2)
         
         self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
         self.directorpartner.Addingdirectorpartneremail(emailaddress)
         self.directorpartner.Addingdirectorpartnerdesignation(designationname)
         self.directorpartner.Entershareholding(shareholding)
         self.directorpartner.ClickonVerifypan()
         self.directorpartner.ClickonaddDirector()


         
     
    @pytest.mark.test 
    def test_10675_addone_directorpartner_clickon_DSA_Reg_giveserror_message(self,setup):
          self.driver = setup
          self.driver.get(self.baseURL) 
          logger.info("User is signing up as DSA Associate")
          self.IAR = DSAAssociateSignup(self.driver) 
          time.sleep(3)
          self.IAR.clickOnSignupLinktext()
          self.IAR.clickOnAssociateOption()
          logger.info("User is filling all the signup details")
          fullname="vidyarathod"
          xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
          xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
          directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 279, 4)
          directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 279, 5)
          directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
          directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

          mobilenumber = random_generator_mobilenumber()
          emailaddress = random_generator_email() + '@viklele.com'
          pan_number = readData(xlfile_pathcompany,  "companypan", 4810, 4)

          self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
          logger.info("User is logged in successfully and on PAN & Details page")

       
          self.Buisnessdetails=BuisnessDetails(self.driver)
          logger.info("Filling Buisness Details page") 
         #time.sleep(2)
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
         #self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
          self.proofofexistencedoc.ProofofExistenceofDirectorpartner(self.proofof_existence_file_path)
          time.sleep(2)
         
          self.directorpartner=DirectorPartnerDetailsPage(self.driver)
          logger.info("add director partner")
          designationname="qa"
          shareholding="10"
          self.directorpartner.ClickAdddirectorPartner()
          self.directorpartner.Addingdirectorpartnerpan(directorpartnerpan_number)
          time.sleep(1)
          self.directorpartner.pandocumentupload(self.pan_file_path)
          self.directorpartner.Addingdirectorpartneraadharno(directorpartneraadhar_number)
          self.directorpartner.aadharnumberupload(self.aadhar_file_path)
          time.sleep(2)
          self.directorpartner.Selectmaritalstatus()
          time.sleep(2)

          self.directorpartner.Addingdirectorpartnermobileno(mobilenumber)
          self.directorpartner.Addingdirectorpartneremail(emailaddress)
          self.directorpartner.Addingdirectorpartnerdesignation(designationname)
          self.directorpartner.Entershareholding(shareholding)
          self.directorpartner.ClickonVerifypan()
          self.directorpartner.ClickonaddDirector()
          time.sleep(1)
          self.directorpartner.scroll_to_element(self.directorpartner.Continue_toBankDocumentbutton)
          time.sleep(4)
          self.directorpartner.clickoncontinuebutton()

          
          mobilenumber = random_generator_mobilenumber()
         # self.directorpartner.AdddirectorPartnerinDSA(self,directorpartnerpan_number,directorpartneraadhar_number,self.pan_file_path,self.aadhar_file_path,mobilenumber,email,designationname,shareholding)

          time.sleep(3)
          actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
          expectedErrorMsg = "You must have to provide at least 2 Directors/Partners Details"

          if(actualErrorMsg == expectedErrorMsg):
            print("You must have to provide at least 2 Directors/Partners Details")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
          else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_add2directorpartner_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False


           
    def test_10672_cancel_button_clickon_adddirector_partner_ofDSAReg_closes_the_adddirector_partner(self,setup):
          self.driver = setup
          self.driver.get(self.baseURL) 
          logger.info("User is signing up as DSA Associate")
          self.IAR = DSAAssociateSignup(self.driver) 
          time.sleep(3)
          self.IAR.clickOnSignupLinktext()
          self.IAR.clickOnAssociateOption()
          logger.info("User is filling all the signup details")
          fullname="vidyarathod"
          xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
          xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
          directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 275, 4)
          directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 275, 5)
          directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
          directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

          mobilenumber = random_generator_mobilenumber()
          emailaddress = random_generator_email() + '@viklele.com'
          pan_number = readData(xlfile_pathcompany,  "companypan", 4380, 4)

          self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
          logger.info("User is logged in successfully and on PAN & Details page")

       
          self.Buisnessdetails=BuisnessDetails(self.driver)
          logger.info("Filling Buisness Details page") 
         #time.sleep(2)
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
         #self.proofofexistencedoc.ProofofExistence(self.proofof_existence_file_path)
          self.proofofexistencedoc.ProofofExistenceofDirectorpartner(self.proofof_existence_file_path)
          time.sleep(2)
         
          self.directorpartner=DirectorPartnerDetailsPage(self.driver)
          logger.info("add director partner")
          designationname="qa"
          shareholding="10"
          self.directorpartner.ClickAdddirectorPartner()
          self.directorpartner.clickoncancelbutton()


    
    def test_10195_click_on_sameasRegistered_adress_checkbox_continueto_adressdetails_page(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(1)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
         xlfile_path=r"C:/Users/Vidya Rathod/OneDrive/Documents/Individual_pan_aadhaar_details_10k.xlsx"
         directorpartnerpan_number = readData(xlfile_path,  "individualpanlist", 275, 4)
         directorpartneraadhar_number = readData(xlfile_path,  "individualpanlist", 275, 5)
         directorpartnerpan_number1 = readData(xlfile_path,  "individualpanlist", 276, 4)
         directorpartneraadhar_number1 = readData(xlfile_path,  "individualpanlist", 276, 5)

         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pan_number = readData(xlfile_pathcompany,  "companypan", 4491, 4)
        # aadhar_number = readData(xlfile_pathcompany,  "companypan", 1146, 5)

         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
         #time.sleep(2)
         self.Buisnessdetails.TeamsizeSelection()
         time.sleep(2)

         self.Addressdetails=AddressDetails(self.driver)
         logger.info("filling address Details page")
         self.Addressdetails.SameAsRegisteadress()


       
    def test_10194_donotclick_onsameas_registeredaddress_checkbox_continue_to_adressdetailspage(self,setup):
         self.driver = setup
         self.driver.get(self.baseURL) 
         logger.info("User is signing up as DSA Associate")
         self.IAR = DSAAssociateSignup(self.driver) 
         time.sleep(1)
         self.IAR.clickOnSignupLinktext()
         self.IAR.clickOnAssociateOption()
         logger.info("User is filling all the signup details")
         fullname="vidyarathod"
         xlfile_pathcompany=r"C:/Users/Vidya Rathod/OneDrive/Documents/Company_pan_from_excel.xlsx"
         mobilenumber = random_generator_mobilenumber()
         emailaddress = random_generator_email() + '@viklele.com'
         pan_number = readData(xlfile_pathcompany,  "companypan", 4517, 4)
        # aadhar_number = readData(xlfile_pathcompany,  "companypan", 1146, 5)

         self.IAR.fillSignUpDetails(fullname,mobilenumber,emailaddress,pan_number,self.otp)
      
         logger.info("User is logged in successfully and on PAN & Details page")

       
         self.Buisnessdetails=BuisnessDetails(self.driver)
         logger.info("Filling Buisness Details page") 
         #time.sleep(2)
         self.Buisnessdetails.TeamsizeSelection()
         time.sleep(2)

         self.Addressdetails=AddressDetails(self.driver)
         logger.info("filling address Details page")
         self.Addressdetails.ClickonContinuetoKYCdocument()



        

         

        
          
          
        

         
              
         
         
    
         


    
         


         

     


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


