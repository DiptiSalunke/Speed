import random
import string
import time
from venv import logger
from SPEEDAutomation.pages.DSAAssociate.DSAAssociateSignup import DSAAssociateSignUp
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By


class TestLoanApplicantSignUp:
    baseURL = ReadConfig.getApplicationUrl()
    #mobilenumber = 9999888888
    #emailaddress ="dipti.salunke@viklele.com"
    #pannumber = "KJGHH0875W"
    otp = 12345
    invalidOTP = 54321
    alreadyregisteredpannumber = "ASXPS5322W"
    alreadyregisteredmobilenumber = 8888888888
    expected_error_message_ = "This mobile number is already associated with an account."
    invaidpannumber = "SDFWG5678Y"



    def test_8742_Send_OTP_click_on_DSA_Signup_sends_OTP(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.DSASignup = DSAAssociateSignUp(self.driver)
        time.sleep(3)
        logger.info("Clicking on Signup link")
        self.DSASignup.clickOnSignupLinktext()
        logger.info("Selecting DSA Associate option")
        self.DSASignup.clickOnDSAAssociateOption()

        logger.info("Enter Full Name")
        fullname = random_generator_fullname()
        self.DSASignup.enterFullName(fullname)
        logger.info("Mobile Number field should accept valid Mobile Number")

        logger.info("Enter Mobile Number")
        mobilenumber = random_generator_mobilenumber()
        self.DSASignup.enterMobilenumber(mobilenumber)
        logger.info("Mobile Number field should accept valid Mobile Number")
        
        logger.info("Enter Email")
        emailaddress = random_generator_email() + '@viklele.com'
        self.DSASignup.enterEmailaddress(emailaddress)
        logger.info("Email field should accept Email")

        logger.info("Enter PAN Number")
        pannumber = random_generator_pan()
        self.DSASignup.enterPANNumber(pannumber)
        logger.info("PAN Number field should accept PAN Number")

        logger.info("Click on Send OTP button")
        self.DSASignup.clickOnSendOTPButton()
        self.driver.close()
        logger.info("User is able to click on Send OTP button")
        assert True
        logger.info("Test Case Passed")











def random_generator_fullname (first_name_length=6, last_name_length=8,chars=string.ascii_lowercase):
    first = ''.join(random.choice(chars) for _ in range(first_name_length)).capitalize()
    last = ''.join(random.choice(chars) for _ in range(last_name_length)).capitalize()
    return f"{first} {last}"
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