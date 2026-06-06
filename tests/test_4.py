from time import sleep

from pages.ProductsPage import ProductsPage
from pages.YourCartPage import YourCartPage


class Test4:

    def test_add_product_to_cart(self, login_saucedemo):
        login_page, products_page = login_saucedemo
        product_name = products_page.add_product_to_cart()
        assert products_page.get_shopping_cart_badge() == '1', 'Número no carrinho está incorreto!'

        products_page.open_shopping_cart()
        cart_page = YourCartPage(driver=products_page.driver)
        assert cart_page.is_your_cart_page(), 'Página inválida para Your Cart'
        assert cart_page.get_first_product_name() == product_name, 'Nome do produto no carrinho está incorreto!'
