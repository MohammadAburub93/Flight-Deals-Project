import datetime

import requests
import os
from dotenv import load_dotenv
import datetime as dt

load_dotenv()


class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self, origin, destination):
        self.token_endpoint = "https://test.api.amadeus.com/v1/security/oauth2/token"
        self.city_search_endpoint = "https://test.api.amadeus.com/v1/reference-data/locations/cities"
        self.flight_endpoint = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        self.client_key = os.getenv("CLIENT_KEY")
        self.client_secret = os.getenv("CLIENT_SECRET")
        self.token = self.create_token()
        self.origin_city_code = origin
        self.arrival_city_code = destination
        self.from_date = dt.datetime.now().date() + datetime.timedelta(days=1)
        self.to_date = dt.datetime.now().date() + datetime.timedelta(days=180)

    def create_token(self):
        parameters = {
            "grant_type": "client_credentials",
            "client_id": self.client_key,
            "client_secret": self.client_secret,
        }
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        token_response = requests.post(url=self.token_endpoint, headers=headers, data=parameters)
        return token_response.json()["access_token"]

    def city_code(self, city_name):
        auth_data = {"Authorization": f"Bearer {self.token}"}
        city_parameters = {
            "keyword": city_name
        }
        response = requests.get(url=self.city_search_endpoint, params=city_parameters, headers=auth_data)
        city_data = response.json()
        city_code = city_data["data"][0]["iataCode"]
        return city_code

    def flight_search(self):
        headers = {"Authorization": f"Bearer {self.token}"}

        query = {
            "originLocationCode": f"{self.origin_city_code}",
            "destinationLocationCode": f"{self.arrival_city_code}",
            "departureDate": f"{self.from_date}",
            "returnDate": f"{self.to_date}",
            "adults": 1,
            "nonStop": "true",
            "currencyCode": "GBP",
            "max": "10",
        }

        response = requests.get(
            url=self.flight_endpoint,
            headers=headers,
            params=query,
        )

        offers = response.json()
        return offers










