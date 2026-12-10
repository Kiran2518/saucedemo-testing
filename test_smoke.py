import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


def login(page: Page, user="standard_user", password="secret_sauce"):
    page.goto(URL)
    page.fill("#user-name", user)
    page.fill("#password", password)
    page.click("#login-button")


def test_valid_login(page: Page):
    login(page)
    expect(page.locator(".inventory_item")).to_have_count(6)


@pytest.mark.parametrize("user,password,message", [
    ("standard_user", "wrong", "do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
    ("locked_out_user", "secret_sauce", "locked out"),
])
def test_invalid_login(page: Page, user, password, message):
    login(page, user, password)
    expect(page.locator("[data-test='error']")).to_contain_text(message)


def test_sort_price_low_to_high(page: Page):
    login(page)
    page.select_option(".product_sort_container", "lohi")
    texts = page.locator(".inventory_item_price").all_inner_texts()
    prices = [float(t.strip("$")) for t in texts]
    assert prices == sorted(prices)


def test_checkout(page: Page):
    login(page)
    page.click("#add-to-cart-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    page.click(".shopping_cart_link")
    page.click("#checkout")
    page.fill("#first-name", "Test")
    page.fill("#last-name", "User")
    page.fill("#postal-code", "500001")
    page.click("#continue")
    page.click("#finish")
    expect(page.locator(".complete-header")).to_contain_text("Thank you")


def test_logout(page: Page):
    login(page)
    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")
    expect(page.locator("#login-button")).to_be_visible()
