from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.BasePage import BasePage


class MenuPage(BasePage):

    menu_icon = (By.ID, 'react-burger-menu-btn')
    close_menu_icon = (By.ID, 'react-burger-cross-btn')
    logout_menu_item = (By.ID, 'logout_sidebar_link')

    def __init__(self, driver):
        super(MenuPage, self).__init__(driver)

    def open_menu(self):
        self.driver.find_element(*self.menu_icon).click()

    def is_menu_open(self):
        close_menu_element = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.close_menu_icon))
        return close_menu_element.is_displayed()

    def click_logout(self):
        self.driver.find_element(*self.logout_menu_item).click()
