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
        print("")

sport = input("What sport do you want to learn about? ")
for activity in activities[1]:
    if activity["Sport"] == sport:
        print(f"A notable athlete from that sport is {activity["Notable Athlete"]}.")