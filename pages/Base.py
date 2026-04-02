import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import openpyxl





class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout



    def scroll_to_bottom(self):
        last_height = self.driver.execute_script(
            "return document.body.scrollHeight"
        )

        while True:
            self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
            )
            time.sleep(1.5)

            new_height = self.driver.execute_script(
                "return document.body.scrollHeight"
            )

            if new_height == last_height:
                break

            last_height = new_height

    def scroll_by_pixels(self, pixels=300):
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
            element
        )

    def find_element(self, locator):
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise Exception(f"Element with locator {locator} not found")

    def find_elements(self, locator):
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
        except TimeoutException:
            raise Exception(f"Elements with locator {locator} not found")

    def click(self, locator):
        element = self.find_element(locator)
        element.click()


    def send_keys(self, locator, text):
        element = self.find_element(locator)
        #element.clear()
        element.send_keys(Keys.CONTROL, 'a')
        element.send_keys(Keys.DELETE)
        element.send_keys(text)

    def file_upload(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)
    
    '''def send_keys(self, locator, text):
        """Clear textbox and send keys (handles React/Vite inputs)"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        
        # Standard clear
        element.clear()

        # If still not empty (React-controlled inputs)
        if element.get_attribute("value") != "":
            self.driver.execute_script("arguments[0].value = '';", element)

        element.send_keys(text)
        return element'''

    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    def is_displayed(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    def wait_for_element_visible(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    

    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def set_implicit_wait(self, time_in_seconds=10):
        self.driver.implicitly_wait(time_in_seconds)

    def getRowCount(file, sheetName):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheetName]
        return (sheet.max_row)
 
    def getColumnCount(file, sheetName):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheetName]
        return (sheet.max_column)
 
    def readData(file, sheetName, rownum, columnno):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheetName]
        return sheet.cell(row=rownum, column=columnno).value
 
    def writeData(file, sheetName, rownum, columnno, data):
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheetName]
        sheet.cell(row=rownum, column=columnno).value = data
        workbook.save(file)



