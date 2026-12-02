#Second Scraper: Every NFL stadium from Wikipedia
# https://en.wikipedia.org/wiki/List_of_current_NFL_stadiums

from bs4 import BeautifulSoup
import requests

WIKI_URL = "https://en.wikipedia.org/wiki/List_of_current_NFL_stadiums"
HEADERS = {"User-Agent": "Mozilla/5.0 (IS 211 Assignment 9"}

def load_page(url):
    response = requests.get(url, headers=HEADERS, timeout=10)
    if response.status_code != 200:
        print(f"The page did not load because {response.status_code}.")
        return None
    return response.text

def clean_text(cell):
    for sup_tag in cell.find_all("sup"):
        sup_tag.decompose()
    text = cell.get_text(" ", strip=True)
    return text.split(" (")[0].strip()

def get_number(text):
    digits = ""
    for char in text:
        if char.isdigit():
            digits = digits + char
    if digits == "":
        return 0
    return int(digits)

def get_stadiums(html):
    soup = BeautifulSoup(html, "html.parser")
    stadium_list = []

    for table in soup.find_all("table", class_="wikitable"):
        if "Capacity" not in table.find("tr").get_text():
            continue

        for row in table.find_all("tr")[1:]:
            cells = row.find_all(["th", "td"])
            stadium = {
                "name": clean_text(cells[1]),
                       "team": cells[2].get_text(" / ", strip=True),
                       "capacity": get_number(clean_text(cells[4])),
                       "surface": clean_text(cells[5]),
                       "roof": clean_text(cells[6]),
                       "opened":  get_number(clean_text(cells[7]))
                       }
            stadium_list.append(stadium)
        break
    return stadium_list

def get_capacity(stadium):
    return stadium["capacity"]

def start_scraper():
    html = load_page(WIKI_URL)
    if html is None:
        return

    stadium_list = get_stadiums(html)
    if len(stadium_list) == 0:
        print("No stadiums found. ")
        return

    stadium_list.sort(key=get_capacity, reverse=True)
    print(f"All {len(stadium_list)} stadiums found. sorted largest to smallest (Wikipedia. )")
    print()
    print()

    rank = 1
    for stadium in stadium_list:
        print(f"Rank {rank}: {stadium['name']} ({stadium['team']})")
        print(f" {stadium['capacity']:,}  seats, {stadium['roof']}, opened {stadium['opened']} ")
        rank = rank + 1



if __name__ == "__main__":

    print("Running scrapper two...")
    start_scraper()