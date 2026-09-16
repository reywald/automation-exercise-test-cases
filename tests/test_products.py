from playwright.sync_api import expect, Page

from pages.home_page import HomePage
from pages.product_list_page import ProductListPage
from pages.product_detail_page import ProductDetailPage
from pages.searched_products_page import SearchedProductsPage
from pages.fragments.added_to_cart import AddedToCartModal
from pages.cart_page import CartPage


def test_products_page(page: Page):
    """
    Verify All Products and product detail page
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.verify_page()

    products.view_product_by_index(1)
    product = ProductDetailPage(page)
    product.verify_page()


def test_search_product(page: Page):
    """
    Search product
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.verify_page()

    products.search_product("winter top")
    searchpage = SearchedProductsPage(page)
    searchpage.verify_page()
    searchpage.verify_search_result(
        count=1, product_text="winter top", ignore=True)
    page.pause()


def test_add_products_to_cart(page: Page):
    """
    Add Products to Cart
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    # page.pause()
    homepage.access_products()
    products = ProductListPage(page)
    products.check_and_close_modal()
    products.verify_page()
    products.check_and_close_ad()

    selected_products = []
    products.add_product_to_cart_by_index(1)
    selected_products.append(products.get_selected_product(1))
    addToCartModal = AddedToCartModal(page)
    addToCartModal.verify_page()
    addToCartModal.continue_shopping()

    products.add_product_to_cart_by_index(2)
    selected_products.append(products.get_selected_product(2))
    addToCartModal.verify_page()
    addToCartModal.view_cart()

    cartpage = CartPage(page)
    cartpage.verify_page()
    cartpage.verify_cart_items(selected_products)


def test_product_quantity_in_cart(page: Page):
    """
    Verify product quantity in cart
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.check_and_close_modal()
    products.verify_page()
    products.check_and_close_ad()

    from random import randrange
    products.view_product_by_index(
        index=randrange(products.get_products_count()))
    product = ProductDetailPage(page)
    product.verify_page()
    product.change_quantity(4)
    product.add_to_cart()

    selected_products = []
    selected_products.append(product.get_product_detail())

    addToCartModal = AddedToCartModal(page)
    addToCartModal.verify_page()
    addToCartModal.view_cart()

    cartpage = CartPage(page)
    cartpage.verify_page()
    # page.pause()
    cartpage.verify_cart_items(selected_products)