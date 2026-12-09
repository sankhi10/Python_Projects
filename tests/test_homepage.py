
import pytest
from pages.home_page import HomePage

class TestHomePage:
    def test_page_loaded_successfully(self, page):
        homepage = HomePage(page, timeout=30000)
        homepage.navigate()
        #assert homepage.verify_page_load()
        assert 'automation' in page.url.lower()

    def test_has_essential_elements(self, page):
        homepage = HomePage(page, timeout=30000)
        homepage.navigate()
        homepage.has_navigation_links()

    def test_has_social_media_icons(self, page):
        homepage = HomePage(page, timeout=30000)
        homepage.navigate()
        homepage.has_social_media_icons()
