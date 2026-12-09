import json

with open("activities.json", "r") as file:
    activities = json.load(file)

for activity in activities[0]:
    print(activity["Movie Title"], "-", activity["Company"], "-", activity["Lead Role"])

for activity in activities[1]:
    print(activity["Sport"],"-", activity["Equipment"], "-", activity["Notable Athlete"])

company = input("Which company are you looking for? ")
for activity in activities[0]:
    if activity["Company"] == company:
        print(activity["Movie Title"], "-", activity["Company"])