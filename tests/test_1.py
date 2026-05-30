from selenium.webdriver.common.by import By

from tests.conftest import url_saucedemo


class Test1:

    def test_click_login(self, open_browser):
        self.driver = open_browser
        self.driver.find_element(By.CSS_SELECTOR, '#login-button').click()

        assert self.driver.current_url == url_saucedemo, 'Página requerida não encontrada!'

        error_message = self.driver.find_element(By.CSS_SELECTOR, '.error-message-container').text
        assert error_message == 'Epic sadface: Username is required', 'Mensagem de erro inválida!'