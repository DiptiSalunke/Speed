from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.keys import Keys

class ProprietorDetailsPage(BasePage):
   
    Aadharnumbertxt_button=(By.ID,"aadhaar-number-input")
   
    Marital_Status_dropdown_button=(By.ID,"mat-select-value-9")
    Marital_Status_dropdown1=(By.ID,"maritalStatusOption-SINGLE")
    Marital_Status_dropdown2=(By.ID,"maritalStatusOption-MARRIED")
    Marital_Status_dropdown3=(By.ID,"maritalStatusOption-DIVORCED")
    Marital_Status_dropdown4=(By.ID,"maritalStatusOption-WIDOWED")
    Marital_Status_dropdown5=(By.ID,"maritalStatusOption-SEPARATED")
    Marital_Status_dropdown6=(By.ID,"maritalStatusOption-OTHER")

    Designationtxt_button=(By.ID,"designation")
    Continue_tobankdocument_button=(By.ID,"proprietorDetailsFormNextButton")
    Previous_button=(By.XPATH,"//button[@id='proprietorDetailsFormPreviousButton']//span[@class='mat-mdc-button-touch-target']")


    
    def EnterAadharnumber(self,aadharnumber):
     self.click(self.Aadharnumbertxt_button)
     #time.sleep(2)
     self.send_keys(self.Aadharnumbertxt_button,aadharnumber)


    def MaritalStatusSelection(self):
     self.click(self.Marital_Status_dropdown_button)
     time.sleep(2)
     self.click(self.Marital_Status_dropdown1)

    def EnterDesignation(self,designationname):
     self.click(self.Designationtxt_button)
     self.send_keys(self.Designationtxt_button,designationname)
     self.click(self.Continue_tobankdocument_button)
     

     


    #def ProprietorDetailsFill(self):
       # self.click(self.Aadharnumber_label)
       # self.Aadharnumbertxt_button("123456789098")
       # self.click(self.Marital_Status_dropdown_button)
        #self.click(self.Marital_Status_dropdown1)
        #self.Designationtxt_button("QA"


    