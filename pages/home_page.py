
from playwright.sync_api import expect

from pages.base_page import BasePage

class HomePage(BasePage):

    # Page URL
    PAGE_URL = "https://ultimateqa.com/automation"
    
    # Page Elements - Based on actual page structure
    PAGE_TITLE = "h1"
    PAGE_HEADING = "h1:has-text('Automation Practice')"
    
    # Navigation Links (main content)


    def __init__(self, page: Page, timeout):
        self.page = page
        self.timeout = timeout
        self.big_page_link = page.get_by_role("link", name="Big Page")
        self.fake_landing_page_link = page.get_by_role("link", name="Fake Landing Page")
        self.fake_pricing_page_link = page.get_by_role("link", name="Fake Pricing Page")
        self.linkedin_icon = page.locator("a[href*='linkedin.com']")
        self.twitter_icon = page.locator("a[href*='twitter.com']")
        self.facebook_icon = page.locator("a[href*='facebook.com']")
       

    def navigate(self, url=None):
        target_url = url if url is not None else self.PAGE_URL
        print(target_url)
        super().navigate(target_url)
        self.verify_page_load()


    def verify_page_load(self):
        self.wait_for_element(self.PAGE_TITLE, state= "visible")

    
    def has_navigation_links(self):
        """ Check if navigation links are present """
        expect(self.big_page_link).to_be_visible()
        expect(self.fake_landing_page_link).to_be_visible()
        expect(self.fake_pricing_page_link).to_be_visible()
    

    def has_social_media_icons(self):
        """ Check if social media icons are present """
        expect(self.linkedin_icon).to_be_visible()
        expect(self.facebook_icon).to_be_visible()
        expect(self.twitter_icon).to_be_visible()
