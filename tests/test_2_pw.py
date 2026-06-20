from time import sleep

from playwright.sync_api import Page, expect


class Test2Pw:

    def test_efetuar_login_pw(self, page: Page):

        page.goto('https://www.saucedemo.com/')
        page.locator('#user-name').fill('standard_user')
        page.locator('data-test=password').fill('secret_sauce')
        page.locator('id=login-button').click()

        assert page.locator('.title').text_content() == 'Products', 'Titulo da pagina Products incorreto!'

        expect(page.locator('.title')).to_have_text('Products')

        expect(page).to_have_url('https://www.saucedemo.com/inventory.html')
