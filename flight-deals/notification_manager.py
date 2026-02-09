smfrom smtplib import SMTP

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self, lowest_price, origin_city, destination_city, from_date, to_date):
        self.username = "mohammad.aburub.93@gmail.com"
        self.password = "xqvtqohvtnwqbgjz"
        self.to_address = "mohammad.aburub.t.93@gmail.com"
        self.lowest_price = lowest_price
        self.origin = origin_city
        self.destination = destination_city
        self.from_date = from_date
        self.to_date = to_date

    def send_email(self):
        with SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=self.username, password=self.password)
            connection.sendmail(
                from_addr=self.username,
                to_addrs=self.to_address,
                msg=f"Subject:Flight offer alert\n\n"
                    f"Only ${self.lowest_price} to fly from {self.origin} to {self.destination}, on {self.from_date}"
                    f"until {self.to_date}"
            )