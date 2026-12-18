import sys


def count_all():
    count = 0
    with open("data/subscribers.csv") as file:
        for line in file:
            if "@" in line:
                count = count + 1
    return count


def count_group(group):
    count = 0
    with open("data/subscribers.csv") as file:
        for line in file:
            if "@" in line:
                parts = line.split(",")
                if parts[3] == group:
                    count = count + 1
    return count


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    if len(sys.argv) > 2:
        group = sys.argv[2]
        if group in ["tea-curious", "gift-buyers", "daily-drinkers"]:
            print(group + ": " + str(count_group(group)))
        else:
            print("No such group: " + group)
    else:
        print("Total subscribers: " + str(count_all()))
        print("tea-curious: " + str(count_group("tea-curious")))
        print("gift-buyers: " + str(count_group("gift-buyers")))
        print("daily-drinkers: " + str(count_group("daily-drinkers")))
