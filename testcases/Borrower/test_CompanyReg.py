import random
import string
import time
from venv import logger
from SPEEDAutomation.pages.Borrower.CompanyReg import CompanyReg
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.common.keys import Keys
from asyncio import timeout
from utilities import XLUtils
import os




class TestCompanyReg:
    baseURL = ReadConfig.getApplicationUrl()
    #mobilenumber = 9999888888
    #emailaddress ="dipti.salunke@viklele.com"
    #pannumber = "KJGHH0875W"
    otp = 12345
    invalidOTP = 54321
    alreadyregisteredpannumber = "MAPPP8888A"
    alreadyregisteredmobilenumber = 8888888888
    expected_error_message_ = "This mobile number is already associated with an account."
    invaidpannumber = "SDFWG5678Y"
    borrower_pan_card = r"C:/Src/Speed/speed/SPEEDAutomation/PAN_Card.pdf"
    address_proof = r"C:/Src/Speed/speed/SPEEDAutomation/Aadhaar_Card.pdf" 
    proof_of_existence = r"C:/Src/Speed/speed/SPEEDAutomation/Proof_of_Existence.pdf"
    bank_statement1 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_1.pdf"
    bank_statement2 = r"C:\Src\Speed\speed\SPEEDAutomation\Bank_Statement_2.pdf"





    @pytest.mark.regression    
    def test_11648_Verify_OTP_click_after_entering_valid_data_with_Non_personal_PAN_on_Borrower_Signup_verifies_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.Company = CompanyReg(self.driver)
        logger.info("Clicking on Signup link")
        self.Company.clickOnSignupLinktext()
        logger.info("Selecting Borrower option")
        self.Company.clickOnBorrowerOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.Company.enterFullName(fullname)
        logger.info("Full Name field should accept valid Full Name")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.Company.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.Company.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Company_pan_gst_details_10k.xlsx")
        sheet = "company_pan_gst_details"
        # Read PAN Number
        data = XLUtils.get_unused_row_as_dict(file_path, sheet)
        pannumber = data["pan"]
        self.Company.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")
        time.sleep(0.5)


        logger.info("Click on Send OTP button")
        self.Company.clickOnSendOTPButton()
        logger.info("User is able to click on Send OTP button")

        logger.info("Enter OTP.")
        self.Company.enterOTP(self.otp)
        logger.info("User should be able to enter valid OTP in OTP field.")

        logger.info("Enter Email OTP.")
        self.Company.enterEmailOTP(self.otp)
        logger.info("User should be able to enter valid Email OTP in OTP field.")

        logger.info("Click on terms and conditions hyperlink")
        self.Company.clickOntermsAndConditionsHyperlink()
        logger.info("User should be able to click on hyperlink")

        logger.info("Click on I Accept button")
        self.Company.clickOnIAcceptButton()
        logger.info("User should be able to click on I Accept button")

        self.Company.set_implicit_wait(20)
        logger.info("Click on Verify OTP button")
        self.Company.clickOnVerifyOTP()
        logger.info("User should be able to click on Verify OTP button and User should be redirected to Borrower Registration Page")
        
        time.sleep(3)
        logger.info("Select team Size")
        self.Company.selectTeamSize()
        logger.info("User should be able to select Team Size")

        logger.info("Click on Continue to Address Details button")
        self.Company.clickOnContinueToAddressDetailsButton()
        logger.info("User should be able to click on on Continue to Address Details button")

        logger.info("Click on Operating Address checkbox")
        self.Company.clickOnOperatingAddressCheckbox()
        logger.info("User should be able to click on Operating Address checkbox")

        logger.info("Click on Continue to KYC Documents button")
        self.Company.clickOnContinueToKYCDocumentsButton()
        logger.info(" User should be able to click on Continue to KYC Documents button")

        time.sleep(3)
        logger.info("Click on Upload button of Borrower PAN Card")
        self.Company.uploadBorrowerPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload Borrower PAN Card")


        self.Company.scroll_to_element(self.Company.button_previousKYCDocuments)
        logger.info("scrolled")

        self.Company.set_implicit_wait(2)
        logger.info("Click on Upload button of Address proof")
        self.Company.uploadAddressProof(self.address_proof)
        logger.info("User should be able to upload Address proof")

        self.Company.set_implicit_wait(2)
        logger.info("Click on Upload button of Proof Of Existence")
        self.Company.uploadProofOfExistence(self.proof_of_existence)
        logger.info("User should be able to upload Proof Of Existence")

        self.Company.scroll_to_element(self.Company.button_previousKYCDocuments)

        
        logger.info("Click on Continue button")
        self.Company.clickOnContinueToDirectorsPartnersDetails()
        logger.info("User clicked on Continue to Proprietor Details button")

        self.Company.set_implicit_wait(20)
        logger.info("Click On Add Director/Partner Button")
        self.Company.clickOnAddDirectorPartnerButton()
        logger.info("User should be able to click on Add Director/Partner Button")

        self.Company.set_implicit_wait(20)
        logger.info("Click on Upload button instead of PAN Number field")
        self.Company.uploadPANCard(self.borrower_pan_card)
        logger.info("User should be able to upload PAN Card")

        logger.info("Click on Upload button of Aadhaar Number")
        self.Company.uploadAadhaarCard(self.address_proof)
        logger.info("User should be able to upload Aadhaar Card")

        logger.info("Enter PAN Number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Number
        PersonalPAN = XLUtils.readData(file_path, sheet, 1001, 4)
        self.Company.enterPANandVerifyClick(PersonalPAN)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Enter Aadhaar number")
        file_path = os.path.join(os.getcwd(), "TestData", "Individual_pan_aadhaar_details_10k.xlsx")
        sheet = "Individual_pan_aadhaar_details"
        # Read PAN Numbers
        aadhaarnumber = XLUtils.readData(file_path, sheet, 1001, 5)
        self.Company.enterAadhaarNumber(aadhaarnumber)
        logger.info("Aadhaar number field should accept valid Aadhaar number")

        logger.info("Select Marital Status")
        self.Company.selectMaritalStatus()
        logger.info("User should be able to select Marital Status")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.Company.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.Company.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter Designation")
        designation = random_generator_designation()
        self.Company.enterDesignation(designation)
        logger.info("Designation field should accept valid Designation")

        logger.info("Enter Shareholding")
        shareholding = partner_shareholding()
        self.Company.enterShareholding(shareholding)
        logger.info("User should be able to enter Shareholding")

        logger.info("Click on Add Button")
        self.Company.clickOnAddButton()
        logger.info("User should be able to click on Add button")
        
        time.sleep(1)
        self.Company.scroll_to_element(self.Company.button_previousDirectorPartnerDetails)
        logger.info("scrolled")

        time.sleep(4)
        logger.info("Click on Continue Button")
        self.Company.clickOnContinueToBankDocuments()
        logger.info("User should be able to click on Add button")


        logger.info("Upload Bank Statements")
        self.Company.uploadBankDocuments(self.bank_statement1)
        logger.info("User should be able to upload Bank Statements")

        self.Company.set_implicit_wait(20)
        self.Company.scroll_to_element(self.Company.PreviousButton_BankStatements)


        logger.info("Click on Continue to Financial and Loan Details button")
        self.Company.clickOnContinueToFinancialAndLoanDetailsButton()
        logger.info("Click on Continue to Financial and Loan Details button")

        time.sleep(3)
        logger.info("Enter Loan Amount")
        loanAmount = random_generator_loan_amount()
        self.Company.enterLoanAmount(loanAmount)
        logger.info("User should be able to enter Loan Amount")      

        logger.info("select Loan Purpose")
        self.Company.selectLoanPurpose()
        logger.info("User should be able to enter Loan Purpose")

        time.sleep(2)
        logger.info("select Loan Purpose as other")
        loanPurposeOther = generate_other_loan_purpose()
        self.Company.enterOtherLoanPurpose(loanPurposeOther)
        logger.info("User should be able to enter Loan Purpose as other")

        time.sleep(1)
        logger.info("Click on Existing Obligaion yes button")
        self.Company.clickOnExistingObligationYes()
        logger.info("User should be able to click on Existing Obligation yes button")

        time.sleep(1)
        logger.info("select Loan Type")
        self.Company.selectLoanType()
        logger.info("User should be able to enter Loan Type")

        logger.info("Enter Bank Name")
        bankName = generate_bank_name()
        self.Company.enterBankName(bankName)
        logger.info("User should be able to enter Bank Name")

        logger.info("Enter EMIAmount")
        emi = generate_random_emi()
        self.Company.enterEMI(emi)
        logger.info("User should be able to enter EMI Amount")

        logger.info("Click on Add Financial Obligation Button")
        self.Company.clickOnAddFinancialObligationButton()
        logger.info("User should be able to click on Add Financial Obligation Button")

        time.sleep(1)
        self.Company.scroll_to_element(self.Company.Button_ContinueToFinancialDocuments)

        logger.info("Click on Continue To Financial Documents Button")
        self.Company.clickOnContinueToFinancialDocumentsButton()
        logger.info("User should be able to click on Continue To Financial Documents Button")

        time.sleep(2)
        logger.info("Click on Upload button of ITR")
        self.Company.uploadITR(self.borrower_pan_card)
        logger.info("User should be able to upload ITR")

        logger.info("Click on Upload button of Address proof")
        self.Company.uploadBalanceSheet(self.borrower_pan_card)
        logger.info("User should be able to upload Address proof")

        time.sleep(1)
        self.Company.scroll_to_element(self.Company.Upload_StatementOfAccount)
        logger.info("scrolled")

        logger.info("Click on Upload button of Proof Of Existence")
        self.Company.uploadProfitAndLossStatement(self.borrower_pan_card)
        logger.info("User should be able to upload Proof Of Existence")

        logger.info("Click on Upload button of SOA")
        self.Company.uploadSOA(self.borrower_pan_card)
        logger.info("User should be able to upload SOA")

        self.Company.scroll_to_element(self.Company.Button_ContinueToTermsAndConditions)
        logger.info("scrolled")

        logger.info("Click on Continue to Terms and Conditions button")
        self.Company.clickOnContinueToTermsAndConditions()
        logger.info("User should be able to click on Continue to Terms and Conditions button")


















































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

def generate_non_personal_pan(entity_type='C'):
    letters = string.ascii_uppercase
    digits = string.digits

    return (
        ''.join(random.choice(letters) for _ in range(3)) +
        entity_type +
        random.choice(letters) +
        ''.join(random.choice(digits) for _ in range(4)) +
        random.choice(letters)
    )

def partner_shareholding():
    return random.randint(10, 45)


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

































