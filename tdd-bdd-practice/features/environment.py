"""
Environment for Behave Testing
"""
import os
from behave import given
from selenium import webdriver

WAIT_SECONDS = int(os.getenv('WAIT_SECONDS', '60'))
BASE_URL = os.getenv('BASE_URL', 'http://localhost:8080')

def before_all(context):
    """Executed once before all tests"""
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--headless")
    options.add_argument("--disable-dev-shm-usage")
    context.driver = webdriver.Chrome(options=options)
    context.driver.implicitly_wait(WAIT_SECONDS)
    context.base_url = BASE_URL
    # -- SET LOG LEVEL: behave --logging-level=ERROR ...
    # context.config.setup_logging()

def after_all(context):
    """Executed after all tests"""
    context.driver.quit()
