from asyncio import timeout
import random
import string
import time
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
    button_fullAgreement = (By.ID, "viewFullAgreementButton") 
    checkbox_agree = (By.ID, "consent-input")
    button_submit_Registration = (By.ID, "termsConditionsFormNextButton")
    button_accept = (By.ID, "iAcceptButton")

    button_cancel = (By.ID, "cancelButton")
    button_kycDocsStepprevious = (By.ID, "kycDocsFormPreviousButton") 
    button_ok = (By.ID, "okButton")
    button_BankDocsStepprevious =(By.ID, "bankDocsFormPreviousButton") 
    button_termsAndConditionsStepprevious =(By.ID, "previousButton")  
    profile_dropdown = (By.XPATH, "//mat-icon[text()='expand_more']")
    dropdownvalue_Logout = (By.ID, "menu_logout")


    def clickOnViewFullAggreementButton(self):
        self.click(self.button_fullAgreement)

    def selectIAggreeCheckbox(self):
        self.click(self.checkbox_agree)

    def clickOnSubmitButton(self):
        self.click(self.button_submit_Registration)
    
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
        accept_button = wait.until(
            EC.element_to_be_clickable(
                (self.button_accept)
            )
        )

        # 5️⃣ Click I Accept
        #accept_button.click()

        #self.click(self.button_accept)

        try:
            accept_button.click()
        except:
            self.driver.execute_script("arguments[0].click();", accept_button)


    def clickOnCancelButton(self):
        self.click(self.button_cancel)

    def clickOnPreviousButtonOfKYCDocumentsStep(self):
        self.click(self.button_kycDocsStepprevious)

        

    def clickOnPreviousButtonOfBankDocumentsStep(self):
        self.click(self.button_BankDocsStepprevious)

    def clickOnPreviousButtonofTermsAndConditionsStep(self):
        self.click(self.button_termsAndConditionsStepprevious)

    
    def clickOnOkButton(self):
        self.click(self.button_ok)

    def clickOnLogoutButton(self):
        self.click(self.profile_dropdown)
        time.sleep(1)
        self.click(self.dropdownvalue_Logout)