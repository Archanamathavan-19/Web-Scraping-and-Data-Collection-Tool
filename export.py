import pandas as pd

def export_data(countries):

    if not countries:
        print("No data available to export.")
        return

    df = pd.DataFrame(countries)

    df.to_csv("countries.csv", index=False)

    df.to_excel("countries.xlsx", index=False)

    print("\nData exported successfully!")
    print("CSV file created.")
    print("Excel file created.")
    print("Total records exported:", len(countries))