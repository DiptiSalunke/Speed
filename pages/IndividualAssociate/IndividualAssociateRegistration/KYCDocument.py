from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.keys import Keys

class KYCDocumentPage(BasePage):
    button_upload_PANCard = (By.XPATH, "//app-file-upload[@id='panCardUpload']//div[@id='uploadContainer']//input[@type='file']")
    #upload_PANCard = (By.CSS_SELECTOR, "input[type='file']")
    button_upload_AdhaarCard = (By.XPATH, "//app-file-upload[@id='aadhaarCardUpload']/div[@id='uploadContainer']//input[@type='file']")
    button_continueToBankDocuments = (By.XPATH, "//span[.=' Continue to Bank Documents ']")
    #button_upload_PANCard = (By.XPATH, "//input[@id='fileInput']//button[@id='browseButton']")
    #pan_file_drop_area = (By.XPATH, "//app-bordered-card[@title='PAN Card']//p[contains(text(),'Drop files here')]")
    #button_upload_AdhaarCard = (By.XPATH, "//app-bordered-card[@title='Aadhaar Card']//mat-icon[@role='img'][normalize-space()='upload']")
    button_PreviousBankDocuments = (By.ID, "bankDocsFormPreviousButton")
    button_previousKYCDocuments = (By.ID, "kycDocsFormPreviousButton") 
    stepper_BankDocuments = (By.XPATH, "//span[@mattooltip='Bank Documents']") 

    def uploadPANCard(self, pan_file_path):
        '''self.click(self.button_upload_PANCard)
        #self.send_keys(self.pan_file_drop_area, pan_file_path)
        pyautogui.write("C:\\Users\\Priya Soni\\OneDrive\\Documents\\399999999900003_20250411T150945_RM_ERP_1.pdf")
        pyautogui.press("enter")'''
        #pan_file_path = r"C:\\src\\issues.pdf"
        self.file_upload(self.button_upload_PANCard, pan_file_path)

    def uploadAdhaarCard(self, adhaar_file_path):
        self.file_upload(self.button_upload_AdhaarCard, adhaar_file_path)

    def clickOnContinuetoBankDocumentButton(self):
        self.click(self.button_continueToBankDocuments)

    def clickOnPreviousButton(self):
        self.click(self.button_previousKYCDocuments)   

    def clickOnPreviousBankDocumentsStepButton(self):
        self.click(self.button_PreviousBankDocuments)   

        

    def clickOnBankDocumentsStepper(self):
        self.click(self.stepper_BankDocuments)

    def uploadKYCDocumentAndContinue(self, pan_file_Path, adhaar_file_path):
         self.uploadPANCard(pan_file_Path)
         time.sleep(0)
         body = self.driver.find_element(By.TAG_NAME, "body")
         body.send_keys(Keys.PAGE_DOWN)
         time.sleep(1)
         self.uploadAdhaarCard(adhaar_file_path)
         time.sleep(2)
         body = self.driver.find_element(By.TAG_NAME, "body")
         body.send_keys(Keys.PAGE_DOWN)
         time.sleep(2)
         self.clickOnContinuetoBankDocumentButton()
        