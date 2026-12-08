
from pages.base_page import BasePage

class HomePage(BasePage):

    # Page URL
    PAGE_URL = "https://ultimateqa.com/automation"

    # Page Elements - Based on actual page structure
    PAGE_TITLE = "h1"
    PAGE_HEADING = "h1:has-text('Automation Practice')"


    def navigation(self, url):
        target_url = url if url is not None else self.PAGE_URL
        super().navigate(target_url)
        self.verify_page_load()
