import requests
import time
from bs4 import BeautifulSoup
from db import create_table, insert_team

# Creates table if it doesn't exist
create_table()

page = 1
all_seen = set()

while True:
    url = f"https://www.scrapethissite.com/pages/forms/?page_num={page}&per_page=25"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    rows = soup.select("tr.team")
    if not rows:
        break

    new_data = 0

    for row in rows:
        cells = [td.text.strip() for td in row.find_all("td")]

        key = (cells[0], cells[1])
        if key in all_seen:
            continue

        all_seen.add(key)

        data = {
            "team": cells[0],
            "year": int(cells[1]),
            "wins": int(cells[2]),
            "losses": int(cells[3]),
            "ot_losses": int(cells[4]) if cells[4] else 0,
            "win_pct": float(cells[5]),
            "goals_for": int(cells[6]),
            "goals_against": int(cells[7]),
            "diff": int(cells[8]),
        }

        insert_team(data)
        new_data += 1

    print(f"Page {page} OK | Added: {new_data}")

    if new_data == 0:
        print("No more new data. Finished, yay!")
        break

    page += 1
    time.sleep(0.5)
