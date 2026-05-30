from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from tests.conftest import url_saucedemo


class Test3:

    def test_logout(self, login_saucedemo):
        self.driver = login_saucedemo
        self.driver.find_element(By.ID, 'react-burger-menu-btn').click()

        close_menu_element = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located((By.ID, 'react-burger-cross-btn')))
        assert close_menu_element.is_displayed(), 'Menu não exibido!'

        # Clicando no botão de logout.
        self.driver.find_element(By.ID, 'logout_sidebar_link').click()
        assert self.driver.current_url == url_saucedemo, 'Página requerida não encontrada!'