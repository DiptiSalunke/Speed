from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from SPEEDAutomation.pages.Base import BasePage

class BuisnessDetails(BasePage):
    GstNumber_txtbox=(By.ID,"gst_numbers")
    calendar_Incorporationdate_icon=(By.ID,"incorpDateToggle")
    calender_date=(By.XPATH,"//span[text()=' 18 ']")
    calendar_Previous_Month = (By.XPATH, "//button[@aria-label='Previous month']//span[@class='mat-mdc-button-touch-target']")
    calendar_Next_Month = (By.XPATH, "//button[@aria-label='Next month']//span[@class='mat-mdc-button-touch-target']")
    textbox_givenname=(By.ID,"given_name")


    Teamsize_dropdown=(By.ID,"mat-select-value-1")
   # Teamsize_dropdown=(By.XPATH,"//span[@class='mat-mdc-select-placeholder mat-mdc-select-min-line ng-tns-c1711764913-60 ng-star-inserted']")
    listitem_teamsize_0_10=(By.ID,"teamSizeOption0-10")
    listitem_teamsize_11_20=(By.ID,"teamSizeOption11-20")
    listitem_teamsize_21_50=(By.ID,"teamSizeOption21-50")
    listitem_teamsize_51_100=(By.ID,"teamSizeOption51-100")
    listitem_teamsize__101_200 =(By.ID,"teamSizeOption101-200")
    listitem_teamsize_201_andmore=(By.ID,"teamSizeOption201 and above")  
    
    button_continueToadressdetail=(By.XPATH, "//span[text()=' Continue to Address Details '] ")  

    def Entergstnumber(self,GSTNumber):
        self.send_keys(self.GstNumber_txtbox,GSTNumber) 

    def IncorporationDate(self):
        self.click(self.calendar_Incorporationdate_icon)
        time.sleep(2)
       # self.click(self.calender_date)
        self.click(self.calendar_Previous_Month)
        time.sleep(2)
        self.click(self.calender_date)
        #self.click(self.calendar_Next_Month)
       # time.sleep(2)


       
        


    def GivenName(self,GivenName):
        self.send_keys(self.textbox_givenname)

    def TeamsizeSelection(self):
        self.click(self.Teamsize_dropdown)
        time.sleep(2)
        self.click(self.listitem_teamsize_11_20)
        time.sleep(2)
        self.click(self.button_continueToadressdetail)
    
   


    
        


    
        

    




                           