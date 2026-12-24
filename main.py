from scraper import scrape_countries
from export import export_data

def main():

    print("COUNTRY INFORMATION WEB SCRAPING TOOL")

    try:
        limit = int(input("\nHow many countries do you want? "))
        if limit <= 0:
            print("Please enter a positive number.")
            return

        countries = scrape_countries(limit)

        if countries:
          print("\nTotal countries collected:", len(countries))

          for country in countries:

              print("\nCountry:", country["Country"])

              print("Capital:", country["Capital"])

              print("Population:", country["Population"])

              print("Area:", country["Area"])

          export_data(countries)

        else:
            print("No country data found.")

    except ValueError:
        print("Please enter numbers only.")
    
    except Exception as e:
         print("Error:", e)

if __name__=="__main__":
    main()
