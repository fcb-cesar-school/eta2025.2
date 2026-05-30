import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

url_saucedemo = 'https://www.saucedemo.com/'

@pytest.fixture
def open_browser():
    options_chrome = Options()
    options_chrome.add_argument('--incognito')
    driver = webdriver.Chrome(options=options_chrome)
    driver.get(url_saucedemo)
    yield driver
    driver.quit()

@pytest.fixture
def login_saucedemo(open_browser):
    driver = open_browser
    driver.find_element(By.CSS_SELECTOR, '#user-name').send_keys('standard_user')
    driver.find_element(By.CSS_SELECTOR, '[name="password"]').send_keys('secret_sauce')
    driver.find_element(By.CSS_SELECTOR, '#login-button').click()
    assert driver.current_url == 'https://www.saucedemo.com/inventory.html', 'URL da página de produtos inválida!'
    yield driver
