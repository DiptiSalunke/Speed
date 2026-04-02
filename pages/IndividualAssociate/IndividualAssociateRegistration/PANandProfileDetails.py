from asyncio import timeout
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from SPEEDAutomation.pages.Base import BasePage

class PANandProfileDetailsPage(BasePage):
    textbox_givenname = (By.ID, "given_name")
    calendar_dateofAnniversary_icon = (By.ID, "doaToggle")
    calendar_Previous_Month = (By.XPATH, "//button[@aria-label='Previous month']//span[@class='mat-mdc-button-touch-target']")
    calendar_Next_Month = (By.XPATH, "//button[@aria-label='Next month']//span[@class='mat-mdc-button-touch-target']")
    calendar_Date = (By.XPATH, "//span[text()=' 8 ']")
    
    
    dropdown_EducationalQualification = (By.ID, "edu_qualification")
    listItem_Eq_Graduate = (By.XPATH, "//span[normalize-space()='Graduate']")
    listItem_Eq_Undergraduate = (By.XPATH, "//span[normalize-space()='Undergraduate']")
    listItem_Eq_Postgraduate = (By.XPATH, "//span[normalize-space()='Post Graduate']")
    listItem_Eq_Professional = (By.XPATH, "//span[normalize-space()='Professional']")
    dropdown_occupation = (By.ID, "occupation")
    listItem_Occupation_SelfEmployed = (By.XPATH, "//span[normalize-space()='Self Employed']")
    listItem_Occupation_Salaried = (By.XPATH, "//span[normalize-space()='Salaried']")
    listItem_Occupation_Retired = (By.XPATH, "//span[normalize-space()='Retired']")
    listItem_Occupation_Student = (By.XPATH, "//span[normalize-space()='Student']")
    listItem_Occupation_Banker = (By.XPATH, "//span[normalize-space()='Banker']")
    listItem_Occupation_Homemaker = (By.XPATH, "//span[normalize-space()='Homemaker']")
    textbox_experienceInYears = (By.ID, "experience_years")
    button_ContinuetoKYCDoc = (By.XPATH, "//span[.=' Continue to KYC Documents ']")
    button_Previous = (By.ID, "previousButton")
    stepper_KYCDocument = (By.XPATH, "//span[@mattooltip='KYC Documents']")
    field_occupationerror = (By.ID, "mat-mdc-error-6")
    

    def changeGivenName(self, givenName):
        self.send_keys(self.textbox_givenname, givenName)

    
    def selectDateofAnniversary(self):
        #self.send_keys(self.textbox_dateofAnniversary_icon, doa)
        self.click(self.calendar_dateofAnniversary_icon)
        time.sleep(2)
        self.click(self.calendar_Previous_Month)
        time.sleep(2)
        self.click(self.calendar_Date)

    def selectEducationalQualification(self):
        self.click(self.dropdown_EducationalQualification)
        self.click(self.listItem_Eq_Graduate)
        '''self.click(self.listItem_Eq_Postgraduate)
        self.click(self.listItem_Eq_Professional)
        self.click(self.listItem_Eq_Undergraduate)'''

    def selectOccupation(self):
        self.click(self.dropdown_occupation)
        self.click(self.listItem_Occupation_Salaried)
        '''self.click(self.listItem_Occupation_SelfEmployed)
        self.click(self.listItem_Occupation_Retired)
        self.click(self.listItem_Occupation_Student)
        self.click(self.listItem_Occupation_Banker)
        self.click(self.listItem_Occupation_Homemaker)'''

    def enterExperienceInYears(self, experience):
        self.send_keys(self.textbox_experienceInYears, experience)

    def clickOnContinueToKYCDoc(self):
        self.click(self.button_ContinuetoKYCDoc)
    
    def clickonOnPreviousButton(self):
        self.click(self.button_Previous)

    def clickOnKYCDocumentStepper(self):
        self.click(self.stepper_KYCDocument)

    def triggervalidationofOccupation(self):
        # Trigger validation
        '''self.dropdown_occupation.send_keys("")
        self.click(self.textbox_experienceInYears)'''

        occupation = self.driver.find_element(*self.dropdown_occupation)
        occupation.send_keys("")   # focus field

        experience = self.driver.find_element(*self.textbox_experienceInYears)
        experience.click()         # blur → triggers validation

    def fillPanAndDetailsPage(self):
        self.changeGivenName("Pooja")
        #self.selectDateofAnniversary()
        time.sleep(2)
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.PAGE_DOWN)
        time.sleep(2)
        self.selectEducationalQualification()
        time.sleep(2)
        self.selectOccupation()
        time.sleep(2)
        self.enterExperienceInYears("6")
        self.clickOnContinueToKYCDoc()


