import requests
import json
import os

def fetch_search_history():
    if os.path.exists("search_history.json"):
        try:
            with open("search_history.json", "r") as historyJson:
                searchHistory = json.load(historyJson)
                return searchHistory
        except json.JSONDecodeError:
            print("File Corrupted!\nsaved as backup.")
            os.replace("search_history.json", "search_history_backup.json")
            searchHistory = []
            return searchHistory
    else:
        searchHistory = []
        return searchHistory
activeHistory = fetch_search_history()

def country_name_entry():
    country = input("Country Name: ")
    return country

def output_country_details(countryName):
    url = f"https://api.restcountries.com/countries/v5/names.common/{countryName.lower()}"
    headers = {"Authorization" : "Bearer rc_live_232741ee762340e6be681057bca03c3b"}
    try:
        response = requests.get(url, headers = headers)
        
        if (response.status_code == 200) and (len(response.json()["data"]["objects"])>0):
            data = response.json()
            countryDetails = data["data"]["objects"]
        #adding name of country to search history
            activeHistory.append(countryName)

            for country in countryDetails:
                print("Country: ", country["names"]["common"])
                print("Capital: ", country["capitals"]["names"])
                print("Population: ", country["population"])
                print("currencies: ", country["currencies"][0]["name"])

        elif response.status_code == 200:
            print("Country Not Found",)
        else:
            print("Invalid Request Code: ", response.status_code)

    except requests.exceptions.ConnectionError:
        print("No Internet!")

def save_search_history(history):
    with open("search_history.json", "w") as historyJson:
        json.dump(history, historyJson)

def choose_option():
    while True:
        try:
            opt = int(input("Choose Option(1, 2, 3): "))
            if opt in (1,2,3):
                return opt
            print("Invalid Entry! Retry.")
        except ValueError:
            print("Invalid Entry!")

option = 0
while option != 3:
    print(f"{30*"="}")
    print(f"{4*" "}country-details-search{4*" "}")
    print(f"{30*"="}")
    print("1. Search by country")
    print("2. Show history")
    print("3. Quit")

    option = choose_option()

    if option == 1:
        cName = country_name_entry()
        output_country_details(cName)
        save_search_history(activeHistory)#saves search history
        print(f"{15*" "}")
        continue

    elif option == 2:
        print("\nHISTORY")
        for name in activeHistory:
            print(name)
        print(f"{15*" "}")
        continue