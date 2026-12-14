import os
from playwright.sync_api import sync_playwright

URL = 'https://groww.in/'
SEARCH_QUERY = 'SLB'
SCREENSHOT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slb_page.png')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(URL)

    page.wait_for_timeout(3000)

    page.locator('.search-trigger').first.click()
    page.wait_for_timeout(1000)

    search_input = page.locator('input.stiInput').first
    search_input.click()
    search_input.type(SEARCH_QUERY, delay=100)
    page.wait_for_timeout(2000)

    us_stock_result = page.locator(
        '[class*=suggestion]:visible', has_text='US Stock'
    ).filter(has_text=SEARCH_QUERY).first
    us_stock_result.click()

    page.wait_for_timeout(5000)

    page.screenshot(path=SCREENSHOT_PATH, full_page=True)

    price_text = page.locator('[class*=priceBlock]').first.inner_text()
    current_price = price_text.splitlines()[0]
    print(f"Today's stock value of SLB is {current_price}")

    browser.close()
