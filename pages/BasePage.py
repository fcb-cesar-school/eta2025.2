from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


class BasePage:

    shopping_cart_badge = (By.CSS_SELECTOR, '.shopping_cart_badge')
    shopping_cart_icon = (By.CSS_SELECTOR, '.shopping_cart_link')
    page_title = (By.CSS_SELECTOR, '.title')

    def __init__(self, driver, browser=None):
        if driver:
            self.driver = driver
        else:
            if browser == 'chrome':
                options_chrome = Options()
                options_chrome.add_argument('--incognito')
                self.driver = webdriver.Chrome(options=options_chrome)
            elif browser == 'firefox':
                self.driver = webdriver.Firefox()
            elif browser == 'safari':
                self.driver = webdriver.Safari()
            elif browser == 'edge':
                self.driver = webdriver.Edge()
            else:
                raise Exception('Browser não suportado! Escolha outro...')

    def is_url(self, url):
        return self.driver.current_url == url

    def get_shopping_cart_badge(self):
        return self.driver.find_element(*self.shopping_cart_badge).text

    def open_shopping_cart(self):
        self.driver.find_element(*self.shopping_cart_icon).click()

    def has_title(self, title_text):
        return self.driver.find_element(*self.page_title).text == title_text

    def is_page(self, url, title_page):
        return self.is_url(url) and self.has_title(title_page)

    def close_browser(self):
        self.driver.quit()