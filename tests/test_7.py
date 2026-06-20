from time import sleep


class Test7:

    def test_filter_price_low_to_high(self, login_saucedemo):
        login_page, products_page = login_saucedemo
        products_page.filter_products(option='Price (low to high)')
        assert products_page.check_order_price_low_to_high(), 'Ordenação de preços incorreta!'

