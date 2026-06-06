from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class YourCartPage(BasePage):

    url_cart = 'https://www.saucedemo.com/cart.html'
    cart_text = 'Your Cart'
    product_name = (By.CSS_SELECTOR, '.inventory_item_name')
    checkout_btn = (By.ID, 'checkout')

    def __init__(self, driver):
        super(YourCartPage, self).__init__(driver)

    def is_your_cart_page(self):
        return self.is_page(self.url_cart, self.cart_text)

    def get_first_product_name(self):
        return self.driver.find_element(*self.product_name).text

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()
