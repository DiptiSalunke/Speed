from SPEEDAutomation.Locators.commonLocators import CommonLocators
from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.by import By


class AddCampaign(BasePage):
    
    button_addCampaign = (By.ID, "addCampaignButton")
    textbox_campaignCode = (By.ID, "campaignCodeInput")
    textbox_description = (By.ID, "descriptionTextarea")
    #textbox_startDate = (By.ID, "startDateInput")
    calendar_startDate = (By.XPATH, "//mat-datepicker-toggle[@id='startDateToggle']//span[@class='mat-mdc-button-touch-target']")
    calendar_startDate_date = (By.XPATH, "//span[@class='mat-calendar-body-cell-content mat-focus-indicator mat-calendar-body-today']")
    #textbox_endDate = (By.ID, "endDateInput")
    calendar_endDate = (By.XPATH, "//mat-datepicker-toggle[@id='endDateToggle']//span[@class='mat-mdc-button-touch-target']")
    calendar_endDate_date = (By.XPATH, "//span[normalize-space()='30']")
    button_add = (By.ID, "saveButton")
    button_cancel = (By.ID, "cancelButton")


    def clickOnCampaignSubmenu(self):
        self.click(CommonLocators.menu_administration)
        self.click(CommonLocators.administration_menuItem_campaign)

    def clickOnAddCampaignButton(self):
        self.click(self.button_addCampaign)

    def enterCampaignCode(self, campaigncode):
        self.send_keys(self.textbox_campaignCode, campaigncode)

    def enterDescription(self, description):
        self.send_keys(self.textbox_description, description)

    def selectStartDate(self):
        self.click(self.calendar_startDate)
        self.wait_for_element_visible(self.calendar_startDate_date)
        self.click(self.calendar_startDate_date)

    def selectEndDate(self):
        self.click(self.calendar_endDate)
        self.wait_for_element_visible(self.calendar_endDate_date)
        self.click(self.calendar_endDate_date)

    def clickOnAddButton(self):
        self.click(self.button_add)
    
    def clickOnCancelButton(self):
        self.click(self.button_cancel)
