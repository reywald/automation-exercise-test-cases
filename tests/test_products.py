from playwright.sync_api import expect, Page

from pages.home_page import HomePage
from pages.product_list_page import ProductListPage
from pages.product_detail_page import ProductDetailPage
from pages.searched_products_page import SearchedProductsPage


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
