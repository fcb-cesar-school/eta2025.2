from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class LoginPage(BasePage):
    url_login = 'https://www.saucedemo.com/'
    login_btn = (By.CSS_SELECTOR, '#login-button')
    username_error_msg = (By.CSS_SELECTOR, '.error-message-container')
    error_msg_text = 'Epic sadface: Username is required'
    username_field = (By.CSS_SELECTOR, '#user-name')
    password_field = (By.CSS_SELECTOR, '[name="password"]')

    def __init__(self, selected_browser):
        super(LoginPage, self).__init__(driver=None, browser=selected_browser)

    def open_login_page(self):
        self.driver.get(self.url_login)

    def click_login_button(self):
        self.driver.find_element(*self.login_btn).click()

    def is_url_login(self):
        return self.is_url(self.url_login)

    def has_username_error_message(self):
        error_message = self.driver.find_element(*self.username_error_msg).text
        return error_message == self.error_msg_text

    def efetuar_login(self, username='standard_user', password='secret_sauce'):
        self.driver.find_element(*self.username_field).send_keys(username)
        self.driver.find_element(*self.password_field).send_keys(password)
        self.click_login_button()

    def get_shopping_cart_badge(self):
        raise Exception('Not applicable!')