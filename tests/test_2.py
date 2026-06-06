import pytest

from pages.ProductsPage import ProductsPage


class Test2:

    @pytest.mark.parametrize('all_browser', ['chrome', 'safari', 'firefox', 'edge'])
    def test_efetuar_login(self, run_all_browser):
        login_page = run_all_browser
        login_page.efetuar_login()

        products_page = ProductsPage(driver=login_page.driver)
        assert products_page.is_url_products(), 'URL da página de produtos inválida!'
        assert products_page.has_products_title(), 'Título da página de produtos inválido!'
        assert products_page.has_products_list(), 'Lista de produtos não encontrada!'
