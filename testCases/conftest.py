import pytest
from selenium import webdriver

@pytest.fixture()
def setup():
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser== "firefox":
        driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()
    return driver


def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):  # this will return browser value to setup method
    return request.config.getoption("--browser")

########################## pytest Html Report #######################

def pytest_configure(config):
    config._metadata['Project Name']= 'New Commerce'
    config._metadata['Module Name']= 'Customer'
    config._metadata['tester']='Shadaab Hussain Razvi'

@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME",None)
    metadata.pop("Plugins",None)