from asyncio import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
import time


class SEPReg(BasePage):
   
    linktext_signup = (By.ID,"signupLink")
    field_Borrower = (By.ID, "loanApplicantSignupButton")
    textbox_fullname = (By.ID, "full-name-input") 
    textbox_mobilenumber = (By.ID, "mobile-number-input") 
    textbox_email = (By.ID, "email-input") 
    textbox_PANNumber =  (By.ID, "pan-input")  
    button_SendOTP = (By.ID, "send-otp-button")  
    textbox_otpfield = (By.ID, "mobile-otp-input")  
    textbox_emailOTP = (By.ID, "email-otp-input")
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
    button_accept = (By.ID, "iAcceptButton")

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
    Button_ContinueToTermsAndConditions = (By.ID, "financialDocumentUploadFormNextButton")
    hyperlink_termsAndConditions = (By.XPATH, "//a[text()='terms and conditions']")
    textbox_LoanAmount = (By.ID, "loanAmountInput")
    dropdown_LoanPurpose =(By.ID, "loanPurposeSelect")
    #dropdownValue_LoanPurposeAsBusinessExpansion = (By.ID, "loanPurposeOption-BUSINESS_EXPANSION")
    #dropdownValue_LoanPurposeAsBusinessExpansion = (By.XPATH,"//mat-select[@placeholder='Select Loan Purpose']")

    dropdownValue_LoanPurposeAsBusinessExpansion = (By.XPATH, "//mat-option//span[text()='Business Expansion']")
    
    dropdownValue_LoanPurposeOther = (By.ID, "loanPurposeOption-OTHER")
    textBox_OtherLoanPurpose = (By.ID, "otherLoanPurposeInput")
    radioButton_existingLoanYes = (By.ID, "existingLoanYes-input")
    radioButton_existingLoanNo = (By.ID, "existingLoanNo-input")
    dropdown_loanType = (By.ID, "loanTypeSelect")
    dropdownValue_PersonalLoan = (By.ID, "loanTypeOption-PERSONAL_LOAN")
    dropdownValue_BusinessLoan = (By.ID, "loanTypeOption-BUSINESS_LOAN")
    dropdownValue_HomeLoan = (By.ID, "loanTypeOption-HOME_LOAN")
    textBox_BankName = (By.ID, "bankNameInput")
    textBox_EMIField = (By.ID, "emiInput")
    Button_AddObligation = (By.ID, "addButton")
    Button_ContinueToFinancialDocuments = (By.ID, "loanApplicationFormNextButton")

    button_fullAgreement = (By.ID, "viewFullAgreementButton") 
    button_submit_Registration = (By.ID, "termsConditionsFormNextButton")
    button_accept = (By.ID, "iAcceptButton")
    button_cancel = (By.ID, "cancelButton")
    button_ok = (By.ID, "okButton")
    dropdown_Welcome = (By.XPATH, "//mat-icon[text()='expand_more']")
    dropdownValue_Logout = (By.ID, "menu_logout")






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


    def enterEmailOTP(self, otp):
        self.send_keys(self.textbox_emailOTP, otp)

    def clickOnLoginButton(self):
        self.click(self.button_login)

    def clickOnResendOTPButton(self):
        self.click(self.button_ResendOTP)

    def clickOnResetButton(self):
        self.click(self.button_Reset)

    def clickOnVerifyOTP(self):
        #verifyOTP =self.wait_for_clickable((button_VerifyOTP)).click(self.button_VerifyOTP)
        #self.wait_for_clickable(self.button_VerifyOTP).click()

        self.click(self.button_VerifyOTP)

    def clickOnContinueToTermsAndConditions(self):
        self.click(self.Button_ContinueToTermsAndConditions)

    def clickOnViewFullAggreementButton(self):
        self.click(self.button_fullAgreement)

    def clickOnSubmitButton(self):
        self.click(self.button_submit_Registration)
    
    def clickOnIAcceptButton(self):
        wait = WebDriverWait(self.driver, 20)

        # 1️⃣ Wait for Angular Material dialog
        dialog = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "mat-dialog-container")
            )
        )


        # 2️⃣ Locate the SCROLLABLE content inside dialog
        # Angular Material usually uses .mat-dialog-content
        dialog_content = dialog.find_element(By.ID, "dialogContent")  
        

        '''# 3️⃣ Scroll dialog content to bottom (REQUIRED to enable I Accept)
        self.driver.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight",
            dialog_content
        )'''

        self.driver.execute_script("""
        const el = arguments[0];
        let current = 0;
        const step = 150;

        while (current < el.scrollHeight) {
            el.scrollTop = current;
            current += step;
        }
        el.scrollTop = el.scrollHeight;
    """, dialog_content)

        time.sleep(1)

        # 4️⃣ Wait until 'I Accept' button becomes enabled
        accept_button = wait.until(
            EC.element_to_be_clickable(
                (self.button_accept)
            )
        )

        # 5️⃣ Click I Accept
        #accept_button.click()

        #self.click(self.button_accept)

        try:
            accept_button.click()
        except:
            self.driver.execute_script("arguments[0].click();", accept_button)



    def clickOnBusinessLoan(self):
        time.sleep(2)
        self.click(self.radiobutton_businessLoan)
    
    def clickOnContinueButtonOfLoanApplicationType(self):
        self.click(self.button_continueOnLoanApplicationType)

    def selectIncorporationDate(self):
        #self.send_keys(self.textbox_dateofAnniversary_icon, doa)
        self.click(self.calendar_Incorporation_icon)
        time.sleep(1)
        self.click(self.calendar_Previous_Month)
        time.sleep(1)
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

    def uploadITR(self, pan_file_path):
        self.file_upload(self.Upload_IncomeTaxReturn, pan_file_path)  

    def uploadBalanceSheet(self, pan_file_path):
        self.file_upload(self.Upload_BalanceSheet, pan_file_path)  

    def uploadProfitAndLossStatement(self, pan_file_path):
        self.file_upload(self.Upload_ProfitAndLossStatement, pan_file_path)  

    def uploadSOA(self, pan_file_path):
        self.file_upload(self.Upload_StatementOfAccount, pan_file_path)  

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

    
    def clickOntermsAndConditionsHyperlink(self):
        self.click(self.hyperlink_termsAndConditions)

    def enterLoanAmount(self, loanamount):   
       self.send_keys(self.textbox_LoanAmount, loanamount)
    
    '''def selectLoanPurpose(self):
        time.sleep(1)
        self.click(self.dropdown_LoanPurpose)
        time.sleep(1)
        self.click(self.dropdownValue_LoanPurposeAsBusinessExpansion)'''

    '''def selectLoanPurpose(self):
        wait = WebDriverWait(self.driver, 20)

        # Wait until dropdown is clickable
        loan_purpose = wait.until(
            EC.element_to_be_clickable(self.dropdown_LoanPurpose)
        )

        # Scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", loan_purpose)
        time.sleep(0.5)

        loan_purpose.click()

        # Wait for option to be clickable
        option = wait.until(
            EC.element_to_be_clickable(self.dropdownValue_LoanPurposeAsBusinessExpansion)
        )
        option.click()'''


    def selectLoanPurpose(self):
            wait = WebDriverWait(self.driver, 20)

            # Wait until Loan Purpose dropdown is visible
            loan_purpose = wait.until(
                EC.visibility_of_element_located(self.dropdown_LoanPurpose)
            )

            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",loan_purpose)

            # Wait until clickable
            wait.until(EC.element_to_be_clickable(self.dropdown_LoanPurpose))

            # Click using JS (avoids interception)
            self.driver.execute_script("arguments[0].click();", loan_purpose)

            # Wait for overlay option to appear
            option = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//mat-option//span[text()='Other']")))

            # Click option using JS
            self.driver.execute_script("arguments[0].click();", option)


    def enterOtherLoanPurpose(self, OtherLoanPurpose):
        self.send_keys(self.textBox_OtherLoanPurpose, OtherLoanPurpose)

    def clickOnExistingObligationYes(self):
        self.click(self.radioButton_existingLoanYes)

        

    def clickOnAddFinancialObligationButton(self):
        self.click(self.Button_AddObligation)


    def selectLoanType(self):
        self.click(self.dropdown_loanType)
        self.click(self.dropdownValue_PersonalLoan)

    def enterBankName(self, bankname):    
        self.send_keys(self.textBox_BankName, bankname)  

    def enterEMI(self, emi_amount):
        self.send_keys(self.textBox_EMIField, emi_amount) 

    def clickOnContinueToFinancialDocumentsButton(self):
        self.click(self.Button_ContinueToFinancialDocuments) 

    def clickOnLogout(self):
        time.sleep(1)
        self.click(self.dropdown_Welcome)
        time.sleep(1)
        self.click(self.dropdownValue_Logout)



    


      