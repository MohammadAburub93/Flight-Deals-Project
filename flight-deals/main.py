from data_manager import DataManager
from flight_data import FlightData
import time
from flight_search import FlightSearch
from notification_manager import NotificationManager

sheet_data = DataManager()
flight_data = FlightData()

ORIGIN_CITY = "LON"

data_list = sheet_data.getting_rows()
for row in data_list["prices"]:
    city_id = flight_data.city_code(row["city"])
    if row["iataCode"] is None or row["iataCode"] != city_id:
        sheet_data.editing_row(row["id"], city_id)
        time.sleep(3)
    search = FlightSearch(origin=ORIGIN_CITY, destination=city_id)
    offers_data = search.flight_search()
    flight_data.cheepest_flight(offers_data, row["lowestPrice"])
    if flight_data.lowest_price < row["lowestPrice"] and flight_data.lowest_price != 0:
        notify = NotificationManager(lowest_price=flight_data.lowest_price, origin_city=ORIGIN_CITY,
                                     destination_city=city_id, from_date=search.from_date, to_date=search.to_date)
        notify.send_email()
    flight_data.lowest_price = 0



