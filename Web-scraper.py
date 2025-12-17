import requests
from bs4 import BeautifulSoup
import csv


def fetch_page(url):
    """Send request and return parsed HTML"""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_page_title(soup):
    """Extract page title"""
    return soup.title.get_text(strip=True) if soup.title else "Untitled Page"


def extract_links(soup):
    """Collect all links from the page"""
    results = []

    for link in soup.select("a[href]"):
        text = link.get_text(strip=True)
        href = link["href"]
        results.append([text, href])

    return results


def extract_table_data(soup):
    """Extract first table data if exists"""
    table_data = []
    table = soup.find("table")

    if not table:
        return table_data

    for row in table.select("tr"):
        cells = row.find_all(["th", "td"])
        row_values = [cell.get_text(strip=True) for cell in cells]

        if row_values:
            table_data.append(row_values)

    return table_data


def save_to_csv(filename, title, links, table_data):
    """Save scraped data into CSV file"""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Page Title"])
        writer.writerow([title])
        writer.writerow([])

        writer.writerow(["Link Text", "URL"])
        for link in links:
            writer.writerow(link)

        if table_data:
            writer.writerow([])
            writer.writerow(["Table Data"])
            for row in table_data:
                writer.writerow(row)


def main():
    url = "https://example.com" 

    soup = fetch_page(url)

    title = get_page_title(soup)
    links = extract_links(soup)
    table_data = extract_table_data(soup)

    save_to_csv("output_data.csv", title, links, table_data)

    print("Data scraped and saved successfully")


if __name__ == "__main__":
    main()
