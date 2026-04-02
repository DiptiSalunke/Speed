from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from SPEEDAutomation.pages.Base import BasePage

class AddressDetails(BasePage):
    SameAsRegisteredadress_chkbox=(By.ID,"sameAsAbove-input")
    OperatingAdress_txtbox=(By.ID,"mat-input-71")
    OperatingAdressState_txtbox=(By.ID,"operatingStateFormField")
    Operatingcity_txtbox=(By.ID, "mat-input-72")
    Operatingpincode_txtbox=(By.ID,"mat-input-74")
    ContinuetoKYCDocument_button=(By.XPATH,"//span[text()=' Continue to KYC Documents ']")
    Previous_button=(By.ID,"addressDetailsFormPreviousButton")
    

    def SameAsRegisteadress(self):
        self.click(self.SameAsRegisteredadress_chkbox)
        self.click(self.ContinuetoKYCDocument_button)

    def EnterOperatingAdress(self):
        self.OperatingAdress_txtbox("xyz")
        self.Operatingcity_txtbox("pune")
        self.OperatingAdressState_txtbox("Maharashtra")
        self.Operatingpincode_txtbox("416113")
        self.click(self.ContinuetoKYCDocument_button)


    def ClickonContinuetoKYCdocument(self):
        self.click(self.ContinuetoKYCDocument_button)

    def clickonpreviousbutton(self):
        self.click(self.Previous_button)
        

    


        
