import requests
from datetime import datetime
import smtplib
import time

latitude = ######
longitude = ######
sender_email = "#"
sender_pass = "#"


def iss_is_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    # See if my latitude and longitude are within a close area of the ISS latitude and longitude
    
    if latitude - 5 <= iss_latitude <= latitude + 5 and longitude - 5 <= iss_longitude <= longitude + 5:
        return True


def is_night():
    parameters = {
        "lat": latitude,
        "lng": longitude,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()
    current_hour = time_now.hour

    if current_hour >= sunset or current_hour <= sunrise:
        return True


while True:
    time.sleep(60)
    if is_night() and iss_is_overhead():
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=sender_email, password=sender_pass)
            connection.sendmail(
                from_addr=sender_email,
                to_addrs=#,
                msg="Subject:Look in the sky!\n\nThe ISS is within proximity"
            )
            print("Sent email")
