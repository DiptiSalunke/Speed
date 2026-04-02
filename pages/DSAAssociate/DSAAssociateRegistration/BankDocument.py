from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from SPEEDAutomation.pages.Base import BasePage

class BankDocumentPage(BasePage):
    Bank_Statement_upload_button=(By.XPATH,"//app-file-upload[@id='bankStatementsFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    Bank_Statement_upload_buttondirectorpartner=(By.ID,"browseButton")
    Continue_toTermsandCondition=(By.ID,"bankDocumentsFormNextButton")
    Delete_buttonfromBankdocumentpage=(By.ID,"deleteFileIcon-SAMPLE.pdf")
    ViewFullagreement_button=(By.ID,"viewFullAgreementButton") 
    Accept_button=(By.ID,"iAcceptButton")
    Cancel_button=(By.ID,"cancelButton")
    Submitt_Registrationbtn=(By.ID,"termsConditionsFormNextButton")
    
    def BankDocumentUpload(self, BankStatement_file_path1):
       
     self.file_upload(self.Bank_Statement_upload_button,BankStatement_file_path1)
     body = self.driver.find_element(By.TAG_NAME,"body")
     body.send_keys(Keys.PAGE_DOWN)
     time.sleep(1)
     self.click(self.Continue_toTermsandCondition)


    def BankDocumentUploadfordirectorpartner(self,BankStatement_file_path1):
       self.file_upload(self.Bank_Statement_upload_buttondirectorpartner,BankStatement_file_path1)
       body = self.driver.find_element(By.TAG_NAME,"body")
       body.send_keys(Keys.PAGE_DOWN)
       time.sleep(1)
       self.click(self.Continue_toTermsandCondition)




     
     

