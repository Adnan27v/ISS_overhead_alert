import requests
import datetime
from iss_location import get_iss_position
import smtplib

MY_LAT = 42.619838
MY_LNG = -83.129402
USERNAME = #Enter google email here
PASSWORD = #Insert password or key

parameters ={
    "lat": MY_LAT,
    "lng":MY_LNG,
    "tzid": "America/New_York",
    "formatted": 0,
}

response = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()

data = response.json()

now = datetime.datetime.now()

sunrise = data["results"]["sunrise"]
sunset = data["results"]["sunset"]

sunrise_hour = int(sunrise.split("T")[1].split(":")[0])
sunset_hour = int(sunset.split("T")[1].split(":")[0])
now_hour = now.hour

iss_position = get_iss_position() #data is in string format

daylight = sunrise_hour<now_hour<sunset_hour

lat_compare = (MY_LAT-5)<=float(iss_position["latitude"])<=(MY_LAT+5)
lng_compare = (MY_LNG-5)<=float(iss_position["longitude"])<=(MY_LNG+5)

if not(daylight):
   if lat_compare and lng_compare:
       with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
        connection.starttls()
        connection.login(user=USERNAME, password=PASSWORD)
        connection.sendmail(
        from_addr=USERNAME,
        to_addrs=USERNAME,
        msg="Subject:ISS Alert\n Look Outside for ISS quick, right now!!!."
        )
   else:
       print(f"ISS is at LAT: {iss_position['latitude']}, LNG: {iss_position['longitude']}, which is too far from you currently to see.")
else:
    print("Its very bright currently to see ISS")
