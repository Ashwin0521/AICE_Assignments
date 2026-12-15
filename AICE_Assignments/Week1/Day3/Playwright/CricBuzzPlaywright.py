import os
from playwright.sync_api import sync_playwright

URL = 'https://www.cricbuzz.com/cricket-match/live-scores'
SCREENSHOT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cricbuzz_page.png')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(URL)

    page.wait_for_timeout(5000)

    for _ in range(3):
        page.keyboard.press('Control+-')
        page.wait_for_timeout(300)

    page.screenshot(path=SCREENSHOT_PATH, full_page=True)

    first_match_card = page.get_by_text("Scorecard", exact=True).first.locator('xpath=ancestor::div[1]')
    lines = [line.strip() for line in first_match_card.inner_text().splitlines() if line.strip()]

    team_a = lines[1]
    team_b = lines[3]
    result = lines[5]

    print(f"Match is between {team_a} and {team_b} and result is {result}")

    browser.close()
