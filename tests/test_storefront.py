import pytest

from foxtale_automation.constants import FOOTER_LINKS, HERO_CTA_LABELS, PRIMARY_NAV_ITEMS
from foxtale_automation.pages.cart_drawer import CartDrawer
from foxtale_automation.pages.collection_page import CollectionPage
from foxtale_automation.pages.home_page import HomePage
from foxtale_automation.pages.product_page import ProductPage


@pytest.mark.smoke
@pytest.mark.hourly
def test_homepage_header_navigation_links(page):
    home = HomePage(page)
    home.open()

    for label, expected_partial in PRIMARY_NAV_ITEMS:
        home.click_and_wait(page.get_by_role("link", name=label).first)
        assert expected_partial in page.url, f"{label} did not navigate to an expected area. Current URL: {page.url}"
        page.go_back(wait_until="domcontentloaded")
        home.dismiss_overlays()


@pytest.mark.smoke
@pytest.mark.hourly
def test_hero_ctas_navigate(page):
    home = HomePage(page)
    home.open()
    home.assert_hero_ctas_present()

    for label in HERO_CTA_LABELS:
        home.open_hero_cta(label)
        assert page.url != "https://foxtale.in/", f"{label} stayed on the homepage."
        page.go_back(wait_until="domcontentloaded")
        home.dismiss_overlays()


@pytest.mark.smoke
@pytest.mark.hourly
def test_collection_product_and_cart_flow(page):
    home = HomePage(page)
    collection = CollectionPage(page)
    product = ProductPage(page)
    cart = CartDrawer(page)

    home.open()
    home.click_and_wait(page.get_by_role("link", name="Skincare").first)
    collection.assert_loaded()
    collection.open_first_product()
    product.assert_loaded()
    product.add_to_cart()
    cart.assert_cart_feedback()


@pytest.mark.smoke
@pytest.mark.hourly
def test_footer_links_are_reachable(page):
    home = HomePage(page)
    home.open()

    for label, expected_partial in FOOTER_LINKS:
        home.click_and_wait(page.get_by_role("link", name=label).first)
        assert expected_partial in page.url, f"{label} did not reach an expected destination. Current URL: {page.url}"
        page.go_back(wait_until="domcontentloaded")

