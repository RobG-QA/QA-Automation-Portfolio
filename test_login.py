from playwright.sync_api import sync_playwright

def test_successful_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        
        page.fill("input#username", "tomsmith")
        page.fill("input#password", "SuperSecretPassword!")
        page.click("button[type='submit']")
        
        assert "You logged into a secure area!" in page.text_content("div#flash")
        page.screenshot(path="login_success.png")
        print("Test passed! Screenshot saved.")
        browser.close()

test_successful_login()