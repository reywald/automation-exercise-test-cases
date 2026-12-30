from playwright.sync_api import expect, Page
import pytest
from random import randint, randrange, sample, choice

from pages.home_page import HomePage
from pages.product_list_page import ProductListPage
from pages.product_detail_page import ProductDetailPage
from pages.searched_products_page import SearchedProductsPage
from pages.fragments.added_to_cart import AddedToCartModal
from pages.cart_page import CartPage
from pages.fragments.category_menu import CategoryMenu
from pages.fragments.brand_menu import BrandMenu
from pages.fragments.review_form import ReviewForm
from pages.fragments.recommended_items import RecommendedItems
from pages.product_category_page import ProductCategoryPage
from pages.product_brand_page import ProductBrandPage
from pages.signup_login_page import SignupLoginPage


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
    searchpage = SearchedProductsPage(page, search_text="winter top")
    searchpage.verify_page()
    searchpage.verify_search_result(count=1, ignore=True)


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
    selected_products.append(products.get_selected_product_by_index(1))
    addToCartModal = AddedToCartModal(page)
    addToCartModal.verify_page()
    addToCartModal.continue_shopping()

    products.add_product_to_cart_by_index(2)
    selected_products.append(products.get_selected_product_by_index(2))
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


def test_remove_products_from_cart(page: Page):
    """
    Remove products from cart
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.check_and_close_modal()
    products.verify_page()
    products.check_and_close_ad()

    # Add random products to cart
    sample_products = sample(
        range(products.get_products_count()), k=randrange(1, 5))
    selected_products = []
    addToCartModal = AddedToCartModal(page)
    for idx in sample_products:
        # page.pause()
        products.add_product_to_cart_by_index(idx)
        selected_products.append(products.get_selected_product_by_index(idx))
        addToCartModal.verify_page()
        addToCartModal.continue_shopping()

    products.access_cart()
    cartpage = CartPage(page)
    cartpage.verify_page()
    cartpage.verify_cart_items(selected_products)

    for target_product in selected_products:
        # target_product = choice(selected_products)
        cartpage.delete_item(target_product["name"])


def test_view_category_products(page: Page):
    """
    View category products
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    categories = CategoryMenu(page)
    categories.verify_page()
    categories.click_category("Women")
    categories.click_sub_category("Dress")

    selected_category = categories.get_selected_category()
    print(selected_category)
    dress_category_page = ProductCategoryPage(
        page, selected_menu=selected_category)
    dress_category_page.verify_page()

    categories.click_category("Men")
    sub_categories = categories.get_sub_categories("Men")
    sub_category = choice(sub_categories)
    categories.click_sub_category(sub_category_name=sub_category)

    selected_category = categories.get_selected_category()
    print(selected_category)
    dress_category_page = ProductCategoryPage(
        page, selected_menu=selected_category)
    dress_category_page.verify_page()


def test_view_and_cart_brand_products(page: Page):
    """
    View & cart brand products
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.verify_page()

    brands = BrandMenu(page)
    brands.verify_page()

    all_brands = brands.get_brands()
    selected_brand = choice(all_brands)
    print(selected_brand)
    brands.click_brand(selected_brand)

    brands_products = ProductBrandPage(page, selected_brand)
    brands_products.verify_page()

    selected_brand = choice(all_brands)
    print(selected_brand)
    brands.click_brand(selected_brand)

    brands_products = ProductBrandPage(page, selected_brand)
    brands_products.verify_page()


@pytest.mark.parametrize(
    "search, count",
    [("winter top", 1),
        ("jeans", 3),]
)
def test_search_products_and_verify_cart_after_login(page: Page, search, count, test_user):
    """
    Search products and verify cart after login
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    products = ProductListPage(page)
    products.verify_page()

    products.search_product(search)
    searchpage = SearchedProductsPage(page, search_text=search)
    searchpage.verify_page()
    searchpage.verify_search_result(count=count, ignore=True)
    # page.pause()

    selected_products = searchpage.get_searched_products_details()
    print(selected_products)
    addToCartModal = AddedToCartModal(page)
    for idx in range(1, searchpage.get_products_count() + 1):
        searchpage.add_product_to_cart_by_index(idx)
        addToCartModal.verify_page()
        addToCartModal.continue_shopping()

    searchpage.access_cart()
    cartpage = CartPage(page)
    cartpage.verify_page()
    cartpage.verify_cart_items(selected_products)

    cartpage.access_signup_login()
    firstname, lastname, email, _, password, *_ = test_user.values()

    login_page = SignupLoginPage(page)
    login_page.verify_page()
    login_page.login_user(email=email,
                          password=password)
    expect(homepage.loggedin_user(f"{firstname} {lastname}")).to_be_visible()

    homepage.access_cart()
    cartpage.verify_page()
    cartpage.verify_cart_items(selected_products)
    cartpage.empty_cart()


def test_add_review_on_product(page: Page, test_review):
    """
    Add review on product
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    homepage.access_products()
    product_list_page = ProductListPage(page)
    product_list_page.verify_page()

    index = randrange(product_list_page.get_products_count())
    product_list_page.view_product_by_index(index)

    product_page = ProductDetailPage(page)
    product_page.verify_page()

    review = ReviewForm(page)
    review.verify_page()
    # page.pause()
    review.fill_review_form(**test_review)
    review.verify_success()


def test_add_to_cart_from_recommended_items(page: Page):
    """
    Add to cart from recommended items
    """
    homepage = HomePage(page)
    homepage.access_home()
    homepage.verify_page()

    recommendeds = RecommendedItems(page)
    recommendeds.verify_page()
    # page.pause()
    print(recommendeds.get_products_count())
    index = randint(1, recommendeds.get_products_count())
    selected_products = [recommendeds.get_selected_product_by_index(index)]
    recommendeds.add_product_to_cart_by_index(index)

    addToCartModal = AddedToCartModal(page)
    addToCartModal.verify_page()
    addToCartModal.view_cart()

    cartpage = CartPage(page)
    cartpage.verify_page()
    cartpage.verify_cart_items(selected_products)
