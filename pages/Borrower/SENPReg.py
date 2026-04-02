from asyncio import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
import time


class SEPNReg(BasePage):
   
    linktext_signup = (By.ID,"signupLink")
    field_Borrower = (By.ID, "loanApplicantSignupButton")
    textbox_fullname = (By.ID, "full-name-input") 
    textbox_mobilenumber = (By.ID, "mobile-number-input") 
    textbox_email = (By.ID, "email-input") 
    textbox_PANNumber =  (By.ID, "pan-input")  
    button_SendOTP = (By.ID, "send-otp-button")  
    textbox_otpfield = (By.ID, "mobile-otp-input")  
    button_VerifyOTP = (By.ID, "verify-otp-button")   
    button_ResendOTP = (By.ID, "resend-otp-button") 
    button_Reset = (By.ID, "reset-form-button")
    dropdown_EmploymentType = (By.ID, "employmentTypeSelect")  
    dropdownValue_SEP = (By.ID, "borrowerOption-Self Employed Professional")
    radiobutton_businessLoan = (By.ID, "borrowerTypeBusiness-input") 
    button_continueOnLoanApplicationType = (By.ID, "borrowerTypeFormContinueButton")  
    calendar_Incorporation_icon = (By.ID, "incorpDateToggle")  
    calendar_Previous_Month = (By.XPATH, "//button[@aria-label='Previous month']//span[@class='mat-mdc-button-touch-target']")
    calendar_Next_Month = (By.XPATH, "//button[@aria-label='Next month']//span[@class='mat-mdc-button-touch-target']")
    calendar_Date = (By.XPATH, "//span[text()=' 8 ']")
    dropdown_TeamSize = (By.ID, "teamSizeSelect")   
    dropdown_teamSizeOption11To20 = (By.ID, "teamSizeOption11-20")
    button_continueToAddressDetails = (By.ID, "businessDetailsFormNextButton")
    checkbox_SameAsRegisteredAddress = (By.ID, "sameAsAbove-input")
    button_continueToKYCDocuments = (By.ID, "businessAddressFormNextButton")
    #UploadButton_BorrowerPANcard = (By.XPATH, "//app-file-upload[@id='companyPanFileUpload']//div[@id='uploadContainer']//button[@id='browseButton']")
    #Upload_Borrower_PANcard = (By.ID, "browseButton")
    
    UploadButton_BorrowerPANcard = (By.XPATH, "//app-file-upload[@id='companyPanFileUpload']//div[@id='uploadContainer']//input[@type='file']")

    UploadButton_AddressProofDocument = (By.XPATH, "//app-file-upload[@id='addressProofFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    #Upload_Addressproof =(By.ID, "browseButton")
    UploadButton_ProofOfExistence = (By.XPATH, "//app-file-upload[@id='proofOfExistenceFileUpload']//div[@id='uploadContainer']//input[@type='file']")  
    #Upload_proofOfExistence =(By.ID, "browseButton")

    button_ContinueToProprietorDetails = (By.ID, "businessKycDocFormNextButton")
    field_AadhaarNumber = (By.ID, "input_aadhaar_number")
    field_Designation = (By.ID, "input_designation")  
    dropdown_MaritalStatus = (By.ID, "input_marital_status") 
    dropdownvalue_Married = (By.XPATH, "//span[text()='Married']")  
    button_ContinueToBankDocuments = (By.ID, "proprietorDetailsFormNextButton")
    UploadButton_BankStatements = (By.ID, "bankStatementsFileUpload") 
    button_ContinueToFinancialAndLoanDetails =(By.ID, "bankDocumentsFormNextButton")
    button_previousKYCDocuments = (By.ID, "businessKycDocFormPreviousButton")
    UploadButton_Bank_statements = (By.XPATH, "//app-file-upload[@id='bankStatementsFileUpload']//div[@id='uploadContainer']//input[@type='file']")
    PreviousButton_BankStatements =(By.ID, "bankDocumentsFormPreviousButton")
    Upload_IncomeTaxReturn = (By.XPATH, "//app-file-upload[@id='incomeTaxUpload']//div[@id='uploadContainer']//input[@type='file']")
    Upload_BalanceSheet = (By.XPATH, "//app-file-upload[@id='balanceSheetUpload']//div[@id='uploadContainer']//input[@type='file']")
    Upload_ProfitAndLossStatement = (By.XPATH, "//app-file-upload[@id='profitLossUpload']//div[@id='uploadContainer']//input[@type='file']")
    Upload_StatementOfAccount = (By.XPATH, "//app-file-upload[@id='statementOfAccountUpload']//div[@id='uploadContainer']//input[@type='file']")




    def selectMaritalStatus(self):
        self.click(self.dropdown_MaritalStatus)
        self.click(self.dropdownvalue_Married)

    def clickOnSignupLinktext(self):
        self.click(self.linktext_signup)

    def clickOnBorrowerOption(self):
        self.click(self.field_Borrower)

    def enterFullName(self, fullname):   
       self.send_keys(self.textbox_fullname, fullname)

    def enterMobilenumber(self, mobilenumber):
        self.send_keys(self.textbox_mobilenumber, mobilenumber)

    def enterEmailaddress(self, emailaddress):     
       self.send_keys(self.textbox_email, emailaddress)

    def enterPANNumber(self, pannumber):
        self.send_keys(self.textbox_PANNumber, pannumber)

    def selectEmploymentTypeAsSEP(self):
        self.click(self.dropdown_EmploymentType)
        self.click(self.dropdownValue_SEP)
    

    def clickOnSendOTPButton(self):      
        self.click(self.button_SendOTP)

    def enterOTP(self, otp):
        self.send_keys(self.textbox_otpfield, otp)

    def clickOnLoginButton(self):
        self.click(self.button_login)

    def clickOnResendOTPButton(self):
        self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        self.click(self.button_Reset)

    def clickOnVerifyOTP(self):
        self.click(self.button_VerifyOTP)

    def clickOnBusinessLoan(self):
        self.click(self.radiobutton_businessLoan)
    
    def clickOnContinueButtonOfLoanApplicationType(self):
        self.click(self.button_continueOnLoanApplicationType)

    def selectIncorporationDate(self):
        #self.send_keys(self.textbox_dateofAnniversary_icon, doa)
        self.click(self.calendar_Incorporation_icon)
        time.sleep(2)
        self.click(self.calendar_Previous_Month)
        time.sleep(2)
        self.click(self.calendar_Date)

    def selectTeamSize(self):
        self.click(self.dropdown_TeamSize)
        self.click(self.dropdown_teamSizeOption11To20)

    def clickOnContinueToAddressDetailsButton(self):
        self.click(self.button_continueToAddressDetails)

    def clickOnOperatingAddressCheckbox(self):
        time.sleep(2)
        self.click(self.checkbox_SameAsRegisteredAddress)

    def clickOnContinueToKYCDocumentsButton(self):
        self.click(self.button_continueToKYCDocuments)

    '''def scroll_whole_page(self):
        self.scroll_to_bottom()'''
    
    def uploadBorrowerPANCard(self, pan_file_path):
        self.file_upload(self.UploadButton_BorrowerPANcard, pan_file_path)  

    def uploadAddressProof(self, addressProof_file_path):
        self.file_upload(self.UploadButton_AddressProofDocument, addressProof_file_path)

    def uploadProofOfExistence(self, poa_file_path):
        self.file_upload(self.UploadButton_ProofOfExistence, poa_file_path)

   

    def clickOnContinueToProprietorDetails(self):
        self.click(self.button_ContinueToProprietorDetails)

    def enterAadhaarNumber(self, aadhaarnumber):   
       self.send_keys(self.field_AadhaarNumber, aadhaarnumber)

    def selectMaritalStatus(self):
        self.click(self.dropdown_MaritalStatus)
        self.click(self.dropdownvalue_Married)

    def enterDesignation(self, designation):
        self.send_keys(self.field_Designation, designation)

    def clickOnContinueToBankDocuments(self):
        self.click(self.button_ContinueToBankDocuments)


    def uploadBankDocuments(self, bankdocuments_file_path):
        self.file_upload(self.UploadButton_Bank_statements, bankdocuments_file_path)

    def clickOnContinueToFinancialAndLoanDetailsButton(self):
        self.click(self.button_ContinueToFinancialAndLoanDetails)


    


      