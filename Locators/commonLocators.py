from SPEEDAutomation.pages.Base import BasePage
from selenium.webdriver.common.by import By


class CommonLocators(BasePage):
    #---------Administration Menu and their menu Items----------------
    menu_administration = (By.XPATH, "//span[normalize-space()='Administration']")
    administration_menuItem_staff = (By.ID, "menu_user")
    administration_menuItem_role = (By.ID, "menu_role")
    administration_menuItem_campaign = (By.ID, "menu_campaigns")
    administration_menuItem_partnerManagement = (By.ID, "menu_partner_management")

    #-------------Reports Menu and their menu items-------------------
    menu_reports = (By.XPATH, "//span[@class='mdc-button__label'][normalize-space()='Reports']")


    #-------------Loan Application Menu and their menu items-------------------
    menu_loanApplication = (By.XPATH, "//span[@class='mdc-button__label'][normalize-space()='Loan Application']")


    #-------------Loan Applicant Menu and their menu items-------------------
    menu_loanApplicant = (By.XPATH, "//span[@class='mdc-button__label'][normalize-space()='Loan Applicant']")

    #-------------Associate Menu and their menu items-------------------
    menu_associate = (By.XPATH, "//span[@class='mdc-button__label'][normalize-space()='Associate']")