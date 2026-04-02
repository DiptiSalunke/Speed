from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.keys import Keys

class BankDocumentPage(BasePage):
    button_upload_bankstatement = (By.XPATH, "//app-file-upload[@id='bankStatementsUpload']//div[@id='uploadContainer']//input[@type='file']")
    button_previous = (By.XPATH, "//span[.='Previous']")
    button_continueToTermsAndConditions = (By.XPATH, "//span[.=' Continue to Terms and Conditions ']")
    button_PreviousBankDocuments = (By.ID, "bankDocsFormPreviousButton")
    button_previousKYCDocuments = (By.ID, "kycDocsFormPreviousButton") 


    def uploadBankDocuments(self, bankdocuments_file_path):
        self.file_upload(self.button_upload_bankstatement, bankdocuments_file_path)

    def clickOnPreviousBankDocumentsButton(self):
        self.click(self.button_PreviousBankDocuments)

    def clickOnContinueToTermsAndConditions(self):
        self.click(self.button_continueToTermsAndConditions)

    def uploadBankDocumentsAndContinue(self, bankdocuments_file_path):
        self.uploadBankDocuments(bankdocuments_file_path)
        time.sleep(2)
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.PAGE_DOWN)
        time.sleep(2)
        self.clickOnContinueToTermsAndConditions()
