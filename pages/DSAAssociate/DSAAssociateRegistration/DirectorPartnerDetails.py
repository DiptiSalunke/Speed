from asyncio import timeout, wait
from io import Writer
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from SPEEDAutomation.pages.Base import BasePage
import pytest
from selenium import webdriver


class DirectorPartnerDetailsPage(BasePage):
    button_DirectorPartnerDetails=(By.XPATH, "//span[normalize-space()='Add Directors/Partners']")
    Pannumber_txtbox=(By.ID,"pan-number-input")
    Pannumber_uploadbutton=(By.ID,"panFileInput")
    Aadharnumber_uploadbutton=(By.ID,"aadhaarFileInput")
    Adhaarnumber_txtbox=(By.ID,"aadhaar-number-input")
    Adhaarnumber_uploadbutton=(By.XPATH,"//div[@class='row mx-0']//span[@class='mdc-button__label'][normalize-space()='Upload*']")
    Marital_Status_dropdownbtn=(By.XPATH,"//mat-label[text()='Marital Status']")
    Marital_Status_dropdown1=(By.ID,"marital-status-option-SINGLE")
    Marital_Status_dropdown2=(By.ID,"marital-status-option-MARRIED")
    Marital_Status_dropdown3=(By.ID,"marital-status-option-DIVORCED")
    Marital_Status_dropdown4=(By.ID,"marital-status-option-WIDOWED")
    Marital_Status_dropdown5=(By.ID,"marital-status-option-SEPARATED")
    Marital_Status_dropdown6=(By.ID,"marital-status-option-OTHER")
    MobileNumber_txtbox=(By.ID,"mobile-number-input")
    Email_txtbox=(By.ID,"email-input")
    Designation_txtbox=(By.ID,"designation-input")
    Shareholdig_txtbox=(By.ID,"shareholding-input")
    Pan_Verification_tick=(By.ID,"pan-action-verify-icon")
    Cancel_button=(By.ID,"cancel-Button")
    Add_directorpartnerbutton=(By.ID,"action-button")
    Button_previous=(By.ID,"businessPartnerFormPreviousButton")
    Continue_toBankDocumentbutton=(By.ID,"businessPartnerFormNextButton")
   # Continue_toBankDocumentbutton=(By.XPATH,"//span[text()=' Continue to Bank Documents ']")
    Error_message_forShareholding=(By.ID,"errorLabel")



    def ClickAdddirectorPartner(self):
        self.click(self.button_DirectorPartnerDetails)


    def Addingdirectorpartnerpan(self,pannumber):
      self.send_keys(self.Pannumber_txtbox,pannumber)

    def ClickonVerifypan(self):
      self.click(self.Pan_Verification_tick)

    def Addingdirectorpartneraadharno(self,aadharno):
      self.send_keys(self.Adhaarnumber_txtbox,aadharno)

    def Addingdirectorpartnermobileno(self,mobileno):
      self.send_keys(self.MobileNumber_txtbox,mobileno)

    def Addingdirectorpartneremail(self,email):
      self.send_keys(self.Email_txtbox,email)


    def Addingdirectorpartnerdesignation(self,designationname):
       self.send_keys(self.Designation_txtbox,designationname)
      
      
    def pandocumentupload(self,pancard_filepath):
      self.file_upload(self.Pannumber_uploadbutton,pancard_filepath)


    def aadharnumberupload(self,aadhar_filepath):
      self.file_upload(self.Aadharnumber_uploadbutton,aadhar_filepath)

    def Selectmaritalstatus(self):
      
      self.click(self.Marital_Status_dropdownbtn)
      time.sleep(2)
      self.click(self.Marital_Status_dropdown2)
      time.sleep(2)


    def Entershareholding(self,shareholding):
      self.send_keys(self.Shareholdig_txtbox,shareholding)

    def ClickonaddDirector(self):
      
      self.click(self.Add_directorpartnerbutton)


    def scrollandclick(self):
      element = self.driver.find_element(By.ID, "businessPartnerFormNextButton")
      self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
      self.driver.execute_script("arguments[0].click();", element)
      
      
      #time.sleep(4)
      self.click(self.Continue_toBankDocumentbutton)


    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
            element
        )
        
    def clickoncontinuebutton(self):
        self.click(self.Continue_toBankDocumentbutton)

    def clickoncancelbutton(self):
       self.click(self.Cancel_button)

    def AdddirectorPartnerinDSA(self,pannumber,aadharno,pancard_filepath,aadhar_filepath,mobileno,email,designationname,shareholding):
       self.ClickAdddirectorPartner()
       self.Addingdirectorpartnerpan(pannumber)
       self.Addingdirectorpartneraadharno(aadharno)
       self.pandocumentupload(pancard_filepath)
       self.aadharnumberupload(aadhar_filepath)
       self.Addingdirectorpartnermobileno(mobileno)
       self.Addingdirectorpartneremail(email)
       self.Addingdirectorpartnerdesignation(designationname)
       self.Selectmaritalstatus()
       self.Entershareholding(shareholding)
       self.ClickonaddDirector()
       
       



    








