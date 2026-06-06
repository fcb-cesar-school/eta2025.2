import pytest


class Test1:

    @pytest.mark.parametrize('all_browser', ['chrome', 'safari', 'firefox', 'edge'])
    def test_click_login(self, run_all_browser):
        login_page = run_all_browser
        login_page.click_login_button()
        assert login_page.is_url_login(), 'Página requerida não encontrada!'
        assert login_page.has_username_error_message(), 'Mensagem de erro inválida!'