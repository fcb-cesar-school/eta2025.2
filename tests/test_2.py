from time import sleep
from PIL import Image

from selenium.webdriver.common.by import By


class Test2:

    def test_efetuar_login(self, open_browser):
        self.driver = open_browser
        self.driver.find_element(By.CSS_SELECTOR, '#user-name').send_keys('standard_user')
        self.driver.find_element(By.CSS_SELECTOR, '[name="password"]').send_keys('secret_sauce')
        self.driver.find_element(By.CSS_SELECTOR, '#login-button').click()

        assert self.driver.current_url == 'https://www.saucedemo.com/inventory.html', 'URL da página de produtos inválida!'
        assert self.driver.find_element(By.CSS_SELECTOR, '.title').text == 'Products', 'Título da página de produtos inválido!'
        assert self.driver.find_element(By.CSS_SELECTOR, '.inventory_list').is_displayed(), 'Lista de produtos não encontrada!'
