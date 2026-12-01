import requests as req
import pandas as pd
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

hello = os.getenv("wiw")
print(hello)


# https
def weather_finder(long, lat):
    urll = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current_weather=true"
    response = req.get(urll)
    data = response.json()
    return (
        data["timezone"],
        data["current_weather"]["temperature"],
        data["current_weather"]["windspeed"],
    )


print(weather_finder(77.1025, 28.7041))  # Example coordinates for New Delhi, India

pd_e = pd.DataFrame(
    {"longitude": [77.1025, 2.3522, -0.1276], "latitude": [28.7041, 48.8566, 51.5074]}
)
mpd_e = pd.DataFrame(
    {"longitude": [77.1025, 2.3522, -0.1276], "latitude": [28.7041, 48.8566, 51.5074]}
)
print(pd_e)

plt.figure(figsize=(10, 6))
plt.plot(pd_e["longitude"], pd_e["latitude"], marker="o", linestyle="-", color="b")
plt.title("Geographical Coordinates")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend(["Coordinates"])
plt.grid()

os.makedirs("plots", exist_ok=True)
# to save the cvs file
mpd_e.to_csv("plots/coordinates.csv", index=False)
print("Coordinates saved to plots/coordinates.csv")

# save to jason file

pd_e.to_json("plots/coordinates.json", orient="records")
print("Coordinates saved to plots/coordinates.json")

tv = os.getcwd()
print(tv)

data_salse = "./plots/salse-analysis/data/salse.csv"

if os.path.exists(data_salse):
    print(f"File {data_salse} exists.")
else:
    print(f"File {data_salse} does not exist.")


# class in python they can help to create objects and methods for the objects to store the data and perform operations on the data
class character:
    def __init__(self):
        pass

    def new(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power


new_l = character()

new_l.new("Alice", 100, 20)

low = character()
low.new("Bob", 80, 15)
print(low.name, low.health, low.attack_power)

new_l.name
# using the pandas library to read the csv file and print the data in the csv file
read = pd.read_csv(data_salse)
print(read)

# making a model for the ai

werst=pd.read_csv("./new.csv")
print(werst)