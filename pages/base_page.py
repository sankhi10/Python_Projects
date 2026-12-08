
from playwright.sync_api import Page, Locator, expect, Error


class BasePage:
    def __init__(self, page: Page, timeout: int=30000):
        self.page = page
        self.timeout = timeout

    def _get_element(self, locator: str | Locator):
        if isinstance(locator, str):
            return self.page.locator(locator)
        return locator


    def navigate(self, url: str):
        self.page.goto(url, timeout=self.timeout, wait_until='domcontentloaded')


    def wait_for_element(self, locator, state):
        element = self._get_element(locator)
        element.wait_for(state=state)
        

    
