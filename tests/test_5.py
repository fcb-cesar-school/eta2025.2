from time import sleep

from pages.CheckoutPage import CheckoutPage
from pages.YourCartPage import YourCartPage


class Test5:

    def test_verify_checkout_error_message(self, add_product_to_cart):
        prodcuts_page = add_product_to_cart
        prodcuts_page.open_shopping_cart()
        cart_page = YourCartPage(driver=prodcuts_page.driver)
        cart_page.click_checkout()
        checkout_page = CheckoutPage(driver=cart_page.driver)
        assert checkout_page.is_checkout_page(), 'Página de Checkout está incorreta!'
        assert checkout_page.is_first_name_field_empty(), 'Campo First name não está vazio'
        checkout_page.click_continue()
        assert checkout_page.is_checkout_page(), 'Página de Checkout está incorreta!'
        assert checkout_page.has_first_name_message_error(), 'Mensagem de erro não encontrada!'