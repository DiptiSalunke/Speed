import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import openpyxl
import random
import string
import time
from venv import logger
import pytest
from SPEEDAutomation.pages.IndividualAssociate.IndividualAssociateSignUp import IndividualAssociateSignUp
from SPEEDAutomation.utilities.readProperties import ReadConfig
from SPEEDAutomation.testcases.conftest import setup
from SPEEDAutomation.utilities.customLogger import LoggerImpl
from selenium.webdriver.common.by import By
import os
from utilities import XLUtils





class CommonMethods:
    linktext_signup = (By.ID, "signupLink")
    button_Associate = (By.ID, "associateSignupButton")
    radiobutton_individualAssociate = (By.ID, "indvAssociateRadioBtn-input" )
    button_individualAssociate = (By.ID, "individualAssociateSignupButton")  
    textbox_mobilenumber = (By.ID, "mobile-number-input")
    textbox_emailAddress = (By.ID, "email-input")
    textbox_PANNumber = (By.ID, "pan-input")
    button_SendOTP = (By.ID, "send-otp-button")  
    textbox_otpfield = (By.ID, "mobile-otp-input")
    button_VerifyOTP = (By.ID, "verify-otp-button")
    button_ResendOTP = (By.ID, "resend-otp-button")
    button_Reset = (By.ID, "reset-form-icon")  


    def extractingPANDetails(self, mobilenumber):
        self.click(self.linktext_signup)
        self.click(self.button_Associate)
        self.click(self.radiobutton_individualAssociate)
        self.send_keys(self.textbox_mobilenumber, mobilenumber)
        self.click(self.button_SendOTP)

    