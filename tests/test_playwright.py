from playwright.sync_api import sync_playwright


def test_page_title():
    """Test that page title is 'Flask Demo'"""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        try:
            page.goto("http://localhost:5000")

            # Check page title
            title = page.title()
            assert title == "Flask Demo", f"Expected 'Flask Demo', got '{title}'"
            print("✓ Page title is correct")

        finally:
            browser.close()


if __name__ == "__main__":
    test_page_title()
