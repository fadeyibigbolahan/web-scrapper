import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

def scrape_news():
    """
    Scrapes the latest headlines from a sample news website (Python's own blog)
    and saves them to a timestamped CSV file.
    """
    url = "https://www.prnewswire.com/news-releases/news-releases-list/"
    
    try:
        # Send a GET request to the website
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all news items (adjust the selector based on the actual website)
        # These selectors are examples and will need to be inspected on the target site.
        news_items = soup.find_all('h3', class_='news-title')  # Hypothetical class

        headlines = []
        for item in news_items:
            title = item.get_text().strip()
            link = item.find('a')['href']
            # Ensure the link is absolute
            if link.startswith('/'):
                link = f"https://www.prnewswire.com{link}"
            headlines.append({"title": title, "link": link})

        # Create a filename with the current date and time
        filename = f"news_headlines_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        # Write the data to a CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['title', 'link']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for headline in headlines:
                writer.writerow(headline)
        
        print(f"Successfully scraped {len(headlines)} headlines to {filename}")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching the website: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    scrape_news()