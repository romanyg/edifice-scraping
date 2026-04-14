from playwright.sync_api import sync_playwright

def main():
    print("Starting the scraping process..")
    scrape_site()
    print("Scraping finished successfully")

def scrape_site() -> list[dict]:
    """
    Crawls the website and scrapes property information

    returns:
        scraped_info: list[dict]
    """
    scraped_info = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Extract property listings on the homepage
        print("Scrape property listings on the homepage")
        page.goto("https://repossessedhousesforsale.com/properties/")
        properties_info = extract_info(page.content())
        scraped_info.append(properties_info)

        # Iterate through pages and extract property listings
        while True:

            # Stop scraping if there is no next page button
            next_page_button = page.locator("css=a.page-numbers.next")
            if next_page_button.count() == 0:
                break

            # Navigate and scrape info from the page
            next_page_button.click()
            current_page_number = page.locator("css=span.page-numbers.current").text_content()
            print(f"Scraping page number {current_page_number}")
            properties_info = extract_info(page.content())
            scraped_info.append(properties_info)

    return scraped_info


def extract_info(html):
    pass

if __name__ == "__main__":
    main()