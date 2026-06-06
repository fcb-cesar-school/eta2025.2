from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class CheckoutPage(BasePage):
    url_checkout = 'https://www.saucedemo.com/checkout-step-one.html'
    checkout_text = 'Checkout: Your Information'
    continue_btn = (By.CSS_SELECTOR, '#continue')
    error_message_container = (By.CSS_SELECTOR, '.error-message-container')
    first_name_error_text = 'Error: First Name is required'
    first_name_field = (By.CSS_SELECTOR, '#first-name')

    def __init__(self, driver):
        super(CheckoutPage, self).__init__(driver)

    def is_checkout_page(self):
        return self.is_page(self.url_checkout, self.checkout_text)

    def click_continue(self):
        self.driver.find_element(*self.continue_btn).click()

    def has_first_name_message_error(self):
        return self.driver.find_element(*self.error_message_container).text == self.first_name_error_text

    def is_first_name_field_empty(self):
        return self.driver.find_element(*self.first_name_field).get_attribute('value') == ''