import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from data.data import main_site


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--window-size=1200,800")
    driver = webdriver.Chrome()
    driver.get(main_site)
    yield driver
    driver.quit()




