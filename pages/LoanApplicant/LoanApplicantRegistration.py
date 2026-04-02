from asyncio import timeout
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage


class LoanApplicantSignUp(BasePage):
    # LoanApplicant Login Page
    linktext_signup = (By.XPATH,"//span[text()='Signup']")
    button_DSAAssociate = (By.XPATH, "//button[text()=' DSA Associate ']")
    textbox_fullname = (By.XPATH, "//input[@formcontrolname='full_name']")
    textbox_mobilenumber = (By.XPATH, "//input[@formcontrolname='mobile']")
    textbox_emailAddress = (By.XPATH, "//input[@formcontrolname='email']")
    textbox_PANNumber =  (By.XPATH, "//input[@formcontrolname='pan']")
    button_SendOTP = (By.XPATH, "//span[text()=' Send OTP ']")
    textbox_otpfield = (By.XPATH, "//input[@formcontrolname='otp']")
    button_VerifyOTP = (By.XPATH, "//span[text()=' Verify OTP ']")
    button_ResendOTP = (By.XPATH, "//span[text()=' Resend OTP ']")
    button_Reset = (By.ID, "reset-form-button")


    '''def __init__(self,driver):

        self.driver=driver
        self.wait = WebDriverWait(driver, 10)
        self.timeout = timeout'''
