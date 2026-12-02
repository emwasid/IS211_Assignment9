# First Scraper: Top 20 NFL touchdown
# https://www.cbssports.com/nfl/stats/player/scoring/nfl/regular/qualifiers/


from bs4 import BeautifulSoup
import time
import requests

CBS_URL = "https://www.cbssports.com/nfl/stats/player/scoring/nfl/regular/qualifiers/"
HEADERS = {"User-Agent": "Mozilla/5.0 (IS 211 Assignment 9)"}
PAGES = 10

def load_page(url):
    response = requests.get(url, headers=HEADERS, timeout=10)
    if response.status_code != 200:
        print(f"The page did not load because {response.status_code}.")
        return None
    return response.text

def get_number(text):
    text = text.strip()
    if text.isdigit():
        return int(text)
    return 0

def get_players(soup):
    soup = BeautifulSoup(soup, "html.parser")
    player_list = []

    for table in soup.find_all("table"):
        if "RUTD" not in table.get_text():
            continue

        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) < 8:
                continue

            name = ""

            for link in cells[0].find_all("a"):
                if "/players/" in link.get("href", ""):
                    name = link.get_text(strip=True)


            words = cells[0].get_text(" ", strip=True).split()
            position = words[-2]
            team = words[-1]

            rush_tds = get_number(cells[2].get_text())
            rec_tds = get_number(cells[3].get_text())
            return_tds = get_number(cells[4].get_text()) + get_number(cells[5].get_text()) + get_number(cells[6].get_text())+ get_number(cells[7].get_text())

            player = {"name": name, "position": position, "team": team, "rush": rush_tds, "rec": rec_tds, "tds": rush_tds + rec_tds + return_tds}
            player_list.append(player)
    return player_list


def get_touchdowns(player):
    return player["tds"]

def start_scraper():
    player_list = []
    for page in range(1, PAGES + 1):
        html = load_page(f"{CBS_URL}?page={page}")
        if html is None:
            break
        player_list.extend(get_players(html))
        time.sleep(1)

    if len(player_list) == 0:
        print("No players found")
        return

    player_list.sort(key=get_touchdowns, reverse=True)
    top_players = player_list[:20]

    print("Top 20 NFL TD Leaders, season (CBS Sports)")
    print()

    rank = 1
    for player in top_players:
        print(f"{rank}. {player['name']} - {player['position']}, {player['team']} - {player['tds']} TDs")
        rank = rank + 1













if __name__ == "__main__":
    print("Running scrapper one...")
    start_scraper()



