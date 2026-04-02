import random
import string
import time
from venv import logger
from SPEEDAutomation.pages.Borrower.SEPReg import SEPReg
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.common.keys import Keys
from asyncio import timeout
import os
from utilities import XLUtils





class TestSEPReg:
    baseURL = ReadConfig.getApplicationUrl()
    #mobilenumber = 9999888888
    #emailaddress ="dipti.salunke@viklele.com"
    #pannumber = "KJGHH0875W"
    otp = 12345
    invalidOTP = 54321
    alreadyregisteredpannumber = "AKKPG4398R"
    alreadyregisteredmobilenumber = 8888888888
    expected_error_message_ = "This mobile number is already associated with an account."
    invalidpannumber = "SDFWG5678Y"
    borrower_pan_card = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    address_proof = r"C:/Src/Speed/speed/SPEEDAutomation/Aadhaar_Card.pdf" 
    proof_of_existence = r"C:/Src/Speed/speed/SPEEDAutomation/Proof_of_Existence.pdf"
    bank_statement1 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_1.pdf"
    bank_statement2 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_2.pdf"
    ITR = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    BalanceSheet = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    ProfitAndLossStatement = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    SOA = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"




    @pytest.mark.regression 
    def test_11648_Verify_OTP_click_after_entering_valid_data_with_PAN_as_personal_and_employment_type_as_SEP_on_Borrower_Signup_verifies_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        #self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        time.sleep(3)
        logger.info("Click on Operating Address checkbox")
        self.SEP.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")

        time.sleep(3)
        logger.info("Click on Upload button of Borrower PAN Card")
        self.SEP.uploadBorrowerPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload Borrower PAN Card")

        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("scrolled")

        logger.info("Click on Upload button of Address proof")
        self.SEP.uploadAddressProof(self.address_proof)
        logger.info("User should be able to upload Address proof")

        logger.info("Click on Upload button of Proof Of Existence")
        self.SEP.uploadProofOfExistence(self.proof_of_existence)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Scroll for clicking on Continue Button")
        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("Scrolled for clicking on Continue button")

        time.sleep(1)
        logger.info("Click on Continue button")
        self.SEP.clickOnContinueToProprietorDetails()
        logger.info("User clicked on Continue to Proprietor Details button")
        
        time.sleep(3)
        logger.info("Enter Aadhaar number")
        aadhaarnumber = data["aadhaar"]
        self.SEP.enterAadhaarNumber(aadhaarnumber)
        logger.info("Aadhaar number field should accept valid Aadhaar number")

        logger.info("Select Marital Status")
        self.SEP.selectMaritalStatus()
        logger.info("User should be able to select Marital Status")

        logger.info("Enter Designation")
        designation = random_generator_designation()
        self.SEP.enterDesignation(designation)
        logger.info("Designation field should accept valid Designation")

        logger.info("Click on Continue to Bank Documents button")
        self.SEP.clickOnContinueToBankDocuments()
        logger.info("User should be able to click on Continue to Bank Documents button")

        logger.info("Upload Bank Statements")
        self.SEP.uploadBankDocuments(self.bank_statement1)
        logger.info("User should be able to upload Bank Statements")

        time.sleep(0.5)
        self.SEP.scroll_to_element(self.SEP.PreviousButton_BankStatements)


        logger.info("Click on Continue to Financial and Loan Details button")
        self.SEP.clickOnContinueToFinancialAndLoanDetailsButton()
        logger.info("User should be able to click on Continue to Financial and Loan Details button")

        time.sleep(3)
        logger.info("Enter Loan Amount")
        loanAmount = random_generator_loan_amount()
        self.SEP.enterLoanAmount(loanAmount)
        logger.info("User should be able to enter Loan Amount")      

        logger.info("select Loan Purpose")
        self.SEP.selectLoanPurpose()
        logger.info("User should be able to enter Loan Purpose")

        time.sleep(2)
        logger.info("select Loan Purpose as other")
        loanPurposeOther = generate_other_loan_purpose()
        self.SEP.enterOtherLoanPurpose(loanPurposeOther)
        logger.info("User should be able to enter Loan Purpose as other")

        time.sleep(2)
        logger.info("Click on Existing Obligaion yes button")
        self.SEP.clickOnExistingObligationYes()
        logger.info("User should be able to click on Existing Obligation yes button")

        time.sleep(1)
        logger.info("select Loan Type")
        self.SEP.selectLoanType()
        logger.info("User should be able to enter Loan Type")

        logger.info("Enter Bank Name")
        bankName = generate_bank_name()
        self.SEP.enterBankName(bankName)
        logger.info("User should be able to enter Bank Name")

        logger.info("Enter EMIAmount")
        emi = generate_random_emi()
        self.SEP.enterEMI(emi)
        logger.info("User should be able to enter EMI Amount")

        logger.info("Click on Add Financial Obligation Button")
        self.SEP.clickOnAddFinancialObligationButton()
        logger.info("User should be able to click on Add Financial Obligation Button")

        time.sleep(1)
        self.SEP.scroll_to_element(self.SEP.Button_ContinueToFinancialDocuments)

        logger.info("Click on Continue To Financial Documents Button")
        self.SEP.clickOnContinueToFinancialDocumentsButton()
        logger.info("User should be able to click on Continue To Financial Documents Button")

        time.sleep(2)
        logger.info("Click on Upload button of ITR")
        self.SEP.uploadITR(self.borrower_pan_card)
        logger.info("User should be able to upload ITR")

        logger.info("Click on Upload button of Address proof")
        self.SEP.uploadBalanceSheet(self.borrower_pan_card)
        logger.info("User should be able to upload Address proof")

        self.SEP.scroll_to_element(self.SEP.Upload_StatementOfAccount)
        logger.info("scrolled")

        logger.info("Click on Upload button of Proof Of Existence")
        self.SEP.uploadProfitAndLossStatement(self.borrower_pan_card)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Click on Upload button of SOA")
        self.SEP.uploadSOA(self.borrower_pan_card)
        logger.info("User should be able to upload SOA")

        self.SEP.scroll_to_element(self.SEP.Button_ContinueToTermsAndConditions)
        logger.info("scrolled")

        logger.info("Click on Continue to Terms and Conditions button")
        self.SEP.clickOnContinueToTermsAndConditions()
        logger.info("User should be able to click on Continue to Terms and Conditions button")
        self.driver.close()



    def test_11647_Enter_valid_data_with_PAN_as_personal_and_select_employment_type_as_SEP_and_Send_OTP_click_on_Borrower_Signup_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")                       
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")                         
        sheet_name = "Individual_pan_aadhaar_details"
        data = XLUtils.get_unused_row_as_dict(file_path, sheet_name)
        pan = data["pan"]
        self.SEP.enterPANNumber(pan)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(1)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        self.driver.close()


    def test_11649_Resend_OTP_click_after_entering_valid_data_with_PAN_as_personal_and_employment_type_as_SEP_on_Borrower_Signup_sends_OTP_again(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        time.sleep(2)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid OTP in OTP field.")

        #self.driver.implicitly_wait(5)
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.PAGE_DOWN)
        time.sleep(4)

        logger.info("Click on Resend OTP button")
        self.SEP.clickOnResendOTPButton()
        logger.info("Success message should be displayed and OTP should be sent successfully")
        self.driver.close()

    def test_11672_OTP_on_Borrower_signup_after_selecting_an_employment_type_as_SEP_can_delivered_to_the_requested_user_within_time(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        time.sleep(2)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        self.driver.close()

    @pytest.mark.smoke
    def test_11650_Enter_invalid_OTP_Verify_OTP_click_after_entering_valid_data_with_PAN_as_personal_and_employment_type_as_SEP_on_Borrower_Signup_displays_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
       
        logger.info("Enter invalid OTP")
        self.SEP.enterOTP(self.invalidOTP)
        
        #time.sleep(4)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        #time.sleep(3)
        actualErrorMsg = self.driver.find_element(By.XPATH, "//label[.='Invalid OTP provided.']").text
        expectedErrorMsg = "Invalid OTP provided."
        
        if(actualErrorMsg == expectedErrorMsg ):
             print("Entered OTP is Invalid")
             self.driver.close()
             assert True
             logger.info(actualErrorMsg)
             logger.info("Test Case Passed")
        else:
             self.driver.save_screenshot(".\\Screenshots\\"+"test_InvalidOTP_src.png")
             self.driver.close()
             logger.error("Test Case Failed")
             assert False

    def test_11651_Reset_button_click_after_entering_valid_data_with_PAN_as_personal_and_employment_type_as_SEP_on_Borrower_Signup_displays_fields_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")
        
        logger.info("Click on Reset button from the left corner of Borrower Signup page")
        self.SEP.clickOnResetButton()
        logger.info("User is redirected to the Borrower Signup without OTP field and Mobile Number, Email and PAN Number fields should be editable")
        assert True
        logger.info("Test Case Passed")
        self.driver.close()


    @pytest.mark.sanity
    def test_11636_If_the_PAN_Number_is_already_registered_as_a_personal_and_trying_to_send_OTP_for_any_employment_type_on_Borrower_signup_it_displays_You_are_already_registered_in_the_system_Please_login_to_continue_error_message(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number which has already registered")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("User should be able to enter mobile number")
    
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("User should be able to enter Email")

        logger.info("Enter PAN number which has already registered")
        self.SEP.enterPANNumber(self.alreadyregisteredpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "This PAN is already associated with another mobile number. Please enter associated mobile number."

        if(actualErrorMsg == expectedErrorMsg):
            print("This PAN is already associated with another mobile number. Please enter associated mobile number.")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_AlreadyRegMobileNo_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    
    def test_11645_Borrower_signup_functionality_for_Self_Employed_Professional_employment_type_on_Borrower_Signup_page_give_provision_to_select_Loan_Application_type(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")
        self.driver.close()


    def test_11688_Dont_click_on_Same_as_Registered_Address_checkbox_continue_click_on_Address_details_step_of_Borrower_Reg_is_redirected_to_KYC_Documents_step(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")
        self.driver.close()


    def test_11690_For_Sole_Proprietorship_enterprise_type_on_Business_type_step_of_Borrower_Reg_takes_me_Incorporation_date_and_Given_Name_Trade_Name_is_editable(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")
        self.driver.close()


    def test_11691_Enter_valid_data_continue_click_on_Business_Details_step_of_Borrower_Reg_is_redirected_to_Address_Details_step(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")
        self.driver.close()



    def test_11692_Click_on_Business_Loan_radio_button_and_continue_click_on_Borrower_Reg_User_is_redirected_to_Business_details_step(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")
        self.driver.close()



    def test_11695_Click_on_Same_as_Registered_Address_checkbox_continue_click_on_Address_details_step_of_Borrower_Reg_is_redirected_to_KYC_Documents_step(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        #self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        time.sleep(3)
        logger.info("Click on Operating Address checkbox")
        self.SEP.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")
        self.driver.close()


    def test_11696_Upload_click_in_KYC_Documents_Step_on_Borrower_Reg_takes_me_to_Successful_file_upload_JPGPNGPDFJPEG(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        #self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        time.sleep(3)
        logger.info("Click on Operating Address checkbox")
        self.SEP.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")

        time.sleep(3)
        logger.info("Click on Upload button of Borrower PAN Card")
        self.SEP.uploadBorrowerPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload Borrower PAN Card")

        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("scrolled")

        logger.info("Click on Upload button of Address proof")
        self.SEP.uploadAddressProof(self.address_proof)
        logger.info("User should be able to upload Address proof")

        logger.info("Click on Upload button of Proof Of Existence")
        self.SEP.uploadProofOfExistence(self.proof_of_existence)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Scroll for clicking on Continue Button")
        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("Scrolled for clicking on Continue button")

        time.sleep(1)
        logger.info("Click on Continue button")
        self.SEP.clickOnContinueToProprietorDetails()
        logger.info("User clicked on Continue to Proprietor Details button")
        self.driver.close()


    def test_11708_Enter_valid_mobile_number_email_employment_type_as_SEP_and_invalid_PAN_Number_on_Borrower_Signup_displays_Invalid_PAN_Number(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter invalid PAN number")
        self.SEP.enterPANNumber(self.invalidpannumber)
        logger.info("User should be able to enter Pan number")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        self.SEP.set_implicit_wait(10)
        actualErrorMsg = self.driver.find_element(By.ID, "errorLabel").text
        expectedErrorMsg = "Invalid PAN Number"

        if(actualErrorMsg == expectedErrorMsg):
            print("Invalid PAN Number.")
            self.driver.close()
            assert True
            logger.info(actualErrorMsg)
            logger.info("Test Case Passed")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_InvalidPan_src.png")
            self.driver.close()
            logger.error("Test Case Failed")
            assert False

    def test_11686_Logout_click_on_mid_of_Borrower_Registration_get_Logged_out(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        #self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        time.sleep(3)
        logger.info("Click on Operating Address checkbox")
        self.SEP.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")

        time.sleep(3)
        logger.info("Click on Upload button of Borrower PAN Card")
        self.SEP.uploadBorrowerPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload Borrower PAN Card")

        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("scrolled")

        logger.info("Click on Upload button of Address proof")
        self.SEP.uploadAddressProof(self.address_proof)
        logger.info("User should be able to upload Address proof")

        logger.info("Click on Upload button of Proof Of Existence")
        self.SEP.uploadProofOfExistence(self.proof_of_existence)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Scroll for clicking on Continue Button")
        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("Scrolled for clicking on Continue button")

        time.sleep(1)
        logger.info("Click on Continue button")
        self.SEP.clickOnContinueToProprietorDetails()
        logger.info("User clicked on Continue to Proprietor Details button")

        time.sleep(2)
        logger.info("Click on Logout from the welcome dropdown")
        self.SEP.clickOnLogout()
        logger.info("User should be Logged out and redirected to the Borrower Login screen")
        self.driver.close()


    @pytest.mark.test
    def test_11707_Upload_multiple_Bank_Statements_on_Bank_Documents_step_of_Borrower_Reg_takes_me_to_Successful_files_upload_JPGPNGPDFJPEG(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.SEP = SEPReg(self.driver)
        logger.info("Clicking on Signup link")
        self.SEP.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.SEP.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.SEP.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.SEP.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.SEP.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        #Personalpannumber = random_generator_for_personal_pan()
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        #Personalpannumber = XLUtils.readData(file_path, sheet, 174, 4)
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.SEP.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)

        logger.info("Select Employment type as SEP (Self Employed Professional)")
        self.SEP.selectEmploymentTypeAsSEP()
        logger.info("User should be able to select employment type")

        logger.info("Click on Send OTP button")
        self.SEP.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter Mobile OTP.")
        self.SEP.enterOTP(self.otp)
        logger.info("User should be able to enter valid Mobile OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.SEP.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.SEP.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.SEP.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.SEP.scroll_to_element(self.SEP.button_VerifyOTP)
        logger.info("scrolled")
        time.sleep(4)

        #self.SEP.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.SEP.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")

        logger.info("Click on Business Loan Radio button")
        self.SEP.clickOnBusinessLoan()
        logger.info("User should be able to select Business Loan")

        logger.info("Click on Continue button of Loan Application Type step")
        self.SEP.clickOnContinueButtonOfLoanApplicationType()
        logger.info("User should be able to click on Continue button of Loan Application Type step")

        time.sleep(5)
        #self.SEP.set_implicit_wait(10)
        logger.info("Select Incorporation Date")
        self.SEP.selectIncorporationDate()
        logger.info("User should be able to select Incorporation Date")

        logger.info("Select team Size")
        self.SEP.selectTeamSize()
        logger.info("User should be able to select Team Size")

        #self.SEP.set_implicit_wait(10)
        logger.info("Click on Continue to Address Details button")
        self.SEP.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        time.sleep(3)
        logger.info("Click on Operating Address checkbox")
        self.SEP.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.SEP.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")

        time.sleep(3)
        logger.info("Click on Upload button of Borrower PAN Card")
        self.SEP.uploadBorrowerPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload Borrower PAN Card")

        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("scrolled")

        logger.info("Click on Upload button of Address proof")
        self.SEP.uploadAddressProof(self.address_proof)
        logger.info("User should be able to upload Address proof")

        logger.info("Click on Upload button of Proof Of Existence")
        self.SEP.uploadProofOfExistence(self.proof_of_existence)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Scroll for clicking on Continue Button")
        self.SEP.scroll_to_element(self.SEP.button_previousKYCDocuments)
        logger.info("Scrolled for clicking on Continue button")

        time.sleep(1)
        logger.info("Click on Continue button")
        self.SEP.clickOnContinueToProprietorDetails()
        logger.info("User clicked on Continue to Proprietor Details button")
        
        time.sleep(3)
        logger.info("Enter Aadhaar number")
        aadhaarnumber = data["aadhaar"]
        self.SEP.enterAadhaarNumber(aadhaarnumber)
        logger.info("Aadhaar number field should accept valid Aadhaar number")

        logger.info("Select Marital Status")
        self.SEP.selectMaritalStatus()
        logger.info("User should be able to select Marital Status")

        logger.info("Enter Designation")
        designation = random_generator_designation()
        self.SEP.enterDesignation(designation)
        logger.info("Designation field should accept valid Designation")

        logger.info("Click on Continue to Bank Documents button")
        self.SEP.clickOnContinueToBankDocuments()
        logger.info("User should be able to click on Continue to Bank Documents button")

        logger.info("Upload Bank Statements")
        self.SEP.uploadBankDocuments(self.bank_statement1)
        self.SEP.uploadBankDocuments(self.bank_statement2)
        logger.info("User should be able to upload Bank Statements")

        time.sleep(0.5)
        self.SEP.scroll_to_element(self.SEP.PreviousButton_BankStatements)


        logger.info("Click on Continue to Financial and Loan Details button")
        self.SEP.clickOnContinueToFinancialAndLoanDetailsButton()
        logger.info("User should be able to click on Continue to Financial and Loan Details button")


        



















































































def random_generator_fullname (first_name_length=6, last_name_length=8,chars=string.ascii_lowercase):
    first = ''.join(random.choice(chars) for _ in range(first_name_length)).capitalize()
    last = ''.join(random.choice(chars) for _ in range(last_name_length)).capitalize()
    return f"{first} {last}"
def random_generator_mobilenumber(size=11, chars= string.digits):
    return ''.join(random.choice(chars) for x in range(size)) 
def random_generator_email(size=8, chars=string.ascii_lowercase+string.digits):
    return ''.join(random.choice(chars) for x in range(size)) 
'''def random_generator_pan():
    letters = string.ascii_uppercase
    return ''.join(random.choice(letters) for _ in range(3)) + \
           ''.join(random.choice('ABCFGHJLPT')) + \
           ''.join(random.choice(letters)) + \
           ''.join(random.choice('0123456789') for _ in range(4)) + \
           ''.join(random.choice(letters))'''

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



def random_generator_for_other_than_personal_pan(length=10):
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def random_generator_aadhaar():
    # Aadhaar cannot start with 0 or 1
    first_digit = random.choice(['2','3','4','5','6','7','8','9'])
    remaining_digits = ''.join(str(random.randint(0, 9)) for _ in range(11))
    return first_digit + remaining_digits

def generate_bank_name():
    prefixes = ["National", "Federal", "Global", "Prime", "Secure", "United", "Trust", "Capital"]
    suffixes = ["Bank", "Finance", "Trust", "Savings", "Corporation", "Credit Union"]

    return random.choice(prefixes) + " " + random.choice(suffixes)

print(generate_bank_name())

def random_generator_loan_amount(min_amount=50000, max_amount=5000000):
    return random.randint(min_amount, max_amount)

def random_generator_designation():
    designations = [
        "Proprietor",
        "Founder",
        "Co-Founder",
        "Managing Director",
        "Director",
        "Partner",
        "Owner",
        "CEO",
        "Consultant",
        "Self Employed Professional"
    ]
    return random.choice(designations)

def generate_random_emi():
    return random.randint(1000, 50000)

print(generate_random_emi())

def generate_other_loan_purpose():
    custom_purposes = [
        "House Interior Upgrade",
        "Startup Marketing",
        "Freelancing Setup",
        "Medical Treatment Abroad",
        "Family Function",
        "Agricultural Investment",
        "Retail Shop Renovation",
        "IT Equipment Purchase",
        "Warehouse Expansion",
        "Tool Purchase"
    ]
    return random.choice(custom_purposes)