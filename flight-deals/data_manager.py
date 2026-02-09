import requests
import os
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.username = os.getenv("USER_NAME")
        self.password = os.getenv("PASSWORD")
        self.basic_auth = (self.username, self.password)
        self.sheet_api = "https://api.sheety.co/1411073f10ef0cb90e0870d6e3b86039/flightDeals/prices"

    def getting_rows(self):
        response = requests.get(url=self.sheet_api, auth=self.basic_auth)
        rows_data = response.json()
        return rows_data

    def editing_row(self, id, city_code):
        parameters = {
            "price": {
                "iataCode": city_code,
            }
        }
        requests.put(url=f"{self.sheet_api}/{id}", json=parameters, auth=self.basic_auth)










