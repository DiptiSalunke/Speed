from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.keys import Keys

class KYCDocumentpage(BasePage):
  #  button_companypancard_upload=(By.XPATH,"//app-file-upload[@id='companyPanFileUpload']//span[@class='mat-mdc-button-touch-target']")
    button_companypancard_upload=(By.XPATH,"//app-file-upload[@id='companyPanFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    Delete_button=(By.ID,"deleteFileIcon-Screenshot 2026-01-06 153632.png")
    button_address_dropdown=(By.ID,"mat-select-value-3")
    addressprof_dropdown1=(By.ID,"addressProofOption-AADHAAR_CARD")
    addressprof_dropdown2=(By.ID,"addressProofOption-ELECTRICITY_BILL")
    addressprof_dropdown3=(By.ID,"addressProofOption-WATER_BILL")
    addressprof_dropdown4=(By.ID,"addressProofOption-PASSPORT")
    button_addressprof_upload=(By.XPATH,"//app-file-upload[@id='addressProofFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    #button_addressprof_upload=(By.XPATH,"//app-file-upload[@id='companyPanFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    button_proof_ofExistence=(By.ID,"mat-select-value-5")
    proof_ofExistence_dropdown1=(By.ID,"proofOfExistenceOption-INCORPORATION_CERTIFICATE")
    proof_ofExistence_dropdown2=(By.ID,"proofOfExistenceOption-GST_CERTIFICATE")
    proof_ofExistence_dropdown3=(By.ID,"proofOfExistenceOption-BUSINESS_LICENSE")
   # button_proofOfExistence_upload=(By.XPATH,"//app-file-upload[@id='proofOfExistenceFileUpload']//span[@class='mat-mdc-button-touch-target']")
    button_proof_ofExistence_upload=(By.XPATH,"//app-file-upload[@id='proofOfExistenceFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    button_continue_toProprietorDetails=(By.ID,"kycDocsFormNextButton")
    button_Continueto_Director_partners=(By.XPATH,"//span[text()=' Continue to Directors/Partners Details '] ")
    button_previous=(By.XPATH,"//app-kyc-docs[@class='ng-star-inserted']//button[@id='addressDetailsFormPreviousButton']//span[@class='mat-mdc-button-touch-target']")
    kyc_document_page=(By.XPATH,"//div[text()=' KYC Documents '] ")
    

    def KYCDocumentupload(self, companypan_file_path):
       
     self.file_upload(self.button_companypancard_upload, companypan_file_path)

    def AddressProofupload(self,addressproof_file_path):
     body = self.driver.find_element(By.TAG_NAME,"body")
     body.send_keys(Keys.PAGE_DOWN)
     time.sleep(1)   
     self.file_upload(self.button_addressprof_upload,addressproof_file_path)


    def ProofofExistence(self,proofofexistence_file_path):
     self.file_upload(self.button_proof_ofExistence_upload,proofofexistence_file_path)
     body = self.driver.find_element(By.TAG_NAME,"body")
     body.send_keys(Keys.PAGE_DOWN)
     time.sleep(1)
     self.click(self.button_continue_toProprietorDetails)

    def ProofofExistenceofDirectorpartner(self,proofofexistence_file_path):
      self.file_upload(self.button_proof_ofExistence_upload,proofofexistence_file_path)
      body = self.driver.find_element(By.TAG_NAME,"body")
      body.send_keys(Keys.PAGE_DOWN)
      time.sleep(1)
      self.click(self.button_Continueto_Director_partners)


    

     
        


        

        

        

        