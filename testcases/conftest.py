import logging
from pickle import FALSE
from symtable import Class
from packaging.metadata import Metadata
from selenium import webdriver
import pytest

from SPEEDAutomation.utilities.customLogger import setup_logging


@pytest.fixture()
def setup(browser):
    driver = None
    if browser == 'chrome':
        driver = webdriver.Chrome()
        print("Launching Chrome.........")
        driver.maximize_window()

    elif browser == 'edge':
        driver = webdriver.Edge()
        print("Launching edge.........")
        driver.maximize_window()

    else:
       driver = webdriver.Firefox()
       print("Launching Firefox.......")
       driver.maximize_window()

    return driver



def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):
   return request.config.getoption("--browser")




@pytest.fixture(scope="session", autouse=True)
def configure_logging():
    setup_logging()
    yield
    logging.shutdown()


################ PyTest HTML Report ##############
#It is hook for Adding Environment info to HTML Report
'''@pytest.hookimpl(optionalhook=True)
def pytest_configure(config):
   def pytest_html_metadata(metadata):
      metadata["Project Name"] = "Godown"
      metadata["Module Name"] = "Login"
      metadata["Tester"] = "PriyaSoni"


#It is hook for delete/modify Environment info to HTML Report
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)'''

# This hook lets you add environment info in pytest-html report
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # make sure extra is available
    if not hasattr(config, "_metadata"):
        config._metadata = {}

    config._metadata["Project Name"] = "Speed"
    config._metadata["Module Name"] = "Test"
    config._metadata["Tester"] = "Priya Soni"

# This hook modifies metadata after pytest-html collects it
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata["Project Name"] = "Speed"
    metadata["Module Name"] = "Test"
    metadata["Tester"] = "Priya Soni"

    # Optionally remove unwanted keys
    metadata.pop("Plugins", None)
    metadata.pop("Packages", None)

