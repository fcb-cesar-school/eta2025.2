import pytest

from pages.LoginPage import LoginPage
from pages.ProductsPage import ProductsPage

def pytest_addoption(parser):
    parser.addoption('--selected_browser', default='chrome')

@pytest.fixture
def run_all_browser(all_browser):
    login_page = LoginPage(selected_browser=all_browser)
    login_page.open_login_page()
    yield login_page
    login_page.close_browser()

@pytest.fixture
def open_browser(request):
    browser_option = request.config.getoption('selected_browser').lower()
    login_page = LoginPage(selected_browser=browser_option)
    login_page.open_login_page()
    yield login_page
    login_page.close_browser()

@pytest.fixture
def login_saucedemo(open_browser):
    login_page = open_browser
    login_page.efetuar_login()
    products_page = ProductsPage(login_page.driver)
    assert products_page.is_url_products(), 'URL da página de produtos inválida!'
    yield login_page, products_page

@pytest.fixture
def add_product_to_cart(login_saucedemo):
    login_page, products_page = login_saucedemo
    products_page.add_product_to_cart()
    yield products_page
