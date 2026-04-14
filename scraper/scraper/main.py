from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

import json


def main():
    print("Starting the scraping process..")
    scraped_properties = scrape_site()

    with open("listings.json", "w", encoding="utf-8") as f:
        json.dump(scraped_properties, f)

    print("Scraping finished successfully")


def scrape_site() -> list[dict]:
    """
    Crawls the website by scraping property information on the homepage,
    then navigate to the next page until there are no more listings to scrape.

    returns:
        all_properties(list[dict]): List of all properties extracted from the website
    """
    all_properties = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Extract property listings on the homepage
        print("Scrape property listings on the homepage")
        page.goto("https://repossessedhousesforsale.com/properties/")
        scraped_properties = extract_info(page.content())
        all_properties = all_properties + scraped_properties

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
            scraped_properties = extract_info(page.content())
            all_properties = all_properties + scraped_properties

    return all_properties


def extract_info(html_content: str) -> list[dict]:
    """
    Scrapes properties information from html content such as title, price, location, and link.

    Arguments:
        html_content(str): HTML content of the webpage

    Returns:
        properties[list[dict]]: List of properties information extracted from the html content
    """
    properties = []

    soup = BeautifulSoup(html_content, "html.parser")

    items = soup.find_all("div", itemtype="https://schema.org/House")

    for item in items:
        title_tag = item.select_one(".archive-properties-title-link")

        title = title_tag.get_text(strip=True)
        link = title_tag["href"]

        price = item.select_one('[itemprop="value"]').get_text(strip=True)
        location = item.select_one('[itemprop="address"]').get_text(strip=True)

        properties.append({
            "title": title,
            "price": price,
            "location": location,
            "link": link,
        })

    return properties


if __name__ == "__main__":
    main()