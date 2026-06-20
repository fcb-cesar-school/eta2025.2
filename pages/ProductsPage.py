import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from pages.BasePage import BasePage


class ProductsPage(BasePage):
    url_products = 'https://www.saucedemo.com/inventory.html'
    products_text = 'Products'
    products_list = (By.CSS_SELECTOR, '.inventory_list')
    product_card = (By.CSS_SELECTOR, '.inventory_item')
    product_name = (By.CSS_SELECTOR, '.inventory_item_name')
    remove_btn = (By.CSS_SELECTOR, '.btn_secondary')
    add_to_cart_btn = (By.CSS_SELECTOR, '.btn_primary')
    filter_field = (By.CSS_SELECTOR, '.product_sort_container')
    product_price = (By.CSS_SELECTOR, '.inventory_item_price')

    def __init__(self, driver):
        super(ProductsPage, self).__init__(driver)

    def is_url_products(self):
        return self.is_url(self.url_products)

    def has_products_title(self):
        return self.has_title(self.products_text)

    def has_products_list(self):
        return self.driver.find_element(*self.products_list).is_displayed()

    def add_product_to_cart(self):
        product_list = self.driver.find_elements(*self.product_card)
        random_index = random.randint(0, len(product_list) - 1)
        product_card = product_list[random_index]
        add_to_cart_button = product_card.find_element(*self.add_to_cart_btn)
        if add_to_cart_button.text != 'Add to cart':
            raise Exception('Nome do botão "Add to cart" incorreto!')
        add_to_cart_button.click()
        if product_card.find_element(*self.remove_btn).text != 'Remove':
            raise Exception('Nome de botão "Remove" está incorreto!')
        return product_card.find_element(*self.product_name).text

    def filter_products(self, option):
        filter_select = self.driver.find_element(*self.filter_field)
        Select(filter_select).select_by_visible_text(option)

    def check_order_price_low_to_high(self):
        all_prices = self.driver.find_elements(*self.product_price)
        for i in range(len(all_prices) - 1):
            current_prince = float(all_prices[i].text.replace('$', ''))
            next_price = float(all_prices[i + 1].text.replace('$', ''))
            print(str(current_prince) + ' | | ' + str(next_price))
            if current_prince > next_price:
                return False
        return True




