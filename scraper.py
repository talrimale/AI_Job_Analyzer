from playwright.sync_api import sync_playwright

def extract_page_content(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto(url, timeout=60000)
            page.wait_for_load_state('networkidle')
            
            # Select specific job description containers common in most platforms
            selectors = [
                "#jobDescriptionText", 
                ".job-description", 
                "div[id*='jobDescription']", 
                "main", 
                "article"
            ]
            
            for selector in selectors:
                if page.locator(selector).count() > 0:
                    return page.locator(selector).first.inner_text()[:4000]
            
            return page.locator("body").inner_text()[:4000]
        except Exception as e:
            return f"Error extracting content: {str(e)}"
        finally:
            browser.close()