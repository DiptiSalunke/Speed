from asyncio import timeout, wait
import random
import string
import time
from tkinter import dialog
import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By

from SPEEDAutomation.pages.Base import BasePage


class TermsAndConditionsPage(BasePage):
 View_agreement_button=(By.ID,"viewFullAgreementButton")
 accept_btn=(By.ID,"iAcceptButton")
 Cancel_button=(By.ID,"cancelButton")
 Submitt_Registration_button=(By.ID,"termsConditionsFormNextButton")
 Previous_button=(By.ID,"termsConditionsFormPreviousButton")
 OK_button=(By.ID,"okButton")
 #dialog_body=(By.ID,"dialogContent")
 log_out_img=(By.XPATH,"//button[@id='menu-item-e4f9b7c1-4e98-423d-89de-550e8774737c']//mat-icon")
 logout_button=(By.ID,"menu_logout")


 def clickOnViewFullAggreementButton(self):
       self.click(self.View_agreement_button)

 


 def clickOnIAcceptButton(self):
        '''body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.PAGE_DOWN)'''
        '''dialog = self.driver.find_element(By.ID, "mat-mdc-dialog-0")

        dialog.click()  # focus the dialog
        dialog.send_keys(Keys.PAGE_DOWN)'''
        '''wait = WebDriverWait(driver, 10)

        dialog = wait.until(
        EC.visibility_of_element_located((By.ID, "mat-mdc-dialog-0"))
        )

        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight",
        dialog
        )'''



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
        accept_btn = wait.until(
            EC.element_to_be_clickable(
                (self.accept_btn)
            )
        )

        # 5️⃣ Click I Accept
        #accept_button.click()

        #self.click(self.button_accept)

        try:
         accept_btn   .click()
            
        except:
            self.driver.execute_script("arguments[0].click();", accept_btn)

 def SubmittRegistration(self):
     self.click(self.Submitt_Registration_button)

 def Clickonokbutton(self):
     self.click(self.OK_button)

 def Clickoncancelbutton(self):
     self.click(self.Cancel_button)


 def Logoutclick(self):
     self.click(self.log_out_img)
     time.sleep(2)
     self.click(self.logout_button)


 def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
            element
        )

     



 



 





            
    



     


def SubmittRegistration(self):
     self.click(self.Submitt_Registration_button)

