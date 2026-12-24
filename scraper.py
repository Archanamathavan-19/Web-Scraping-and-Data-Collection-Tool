import requests
from bs4 import BeautifulSoup

def scrape_countries(limit):
    url = "https://www.scrapethissite.com/pages/simple/"

    response = requests.get(url,timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text,"html.parser")

    countries = []
    country_list = soup.find_all("div", class_="country")

    for country in country_list:
        if limit is not None and len(countries) >= limit:
            break

        name = country.select_one(".country-name").get_text(strip=True)

        capital = country.select_one(".country-capital").get_text(strip=True)

        population = country.select_one(".country-population").get_text(strip=True)

        area = country.select_one(".country-area").get_text(strip=True)

        countries.append({
            "Country": name,
            "Capital": capital,
            "Population": population,
            "Area": area
        })

    return countries
