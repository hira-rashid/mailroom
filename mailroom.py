import sys
from datetime import date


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


def count_by_group():
    counts = {"tea-curious": 0, "gift-buyers": 0, "daily-drinkers": 0}
    with open("data/subscribers.csv") as file:
        for line in file:
            if "@" in line:
                group = line.split(",")[3]
                if group in counts:
                    counts[group] = counts[group] + 1
    return counts


def count_joined_since(since_text):
    since = date.fromisoformat(since_text)
    count = 0
    with open("data/subscribers.csv") as file:
        for line in file:
            if "@" in line:
                joined_text = line.split(",")[4]
                joined = date.fromisoformat(joined_text)
                if joined >= since:
                    count = count + 1
    return count


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    counts = count_by_group()
    if len(sys.argv) > 2:
        group = sys.argv[2]
        if group in counts:
            print(group + ": " + str(counts[group]))
        else:
            print("No such group: " + group)
    else:
        print("Total subscribers: " + str(count_all()))
        for group in counts:
            print(group + ": " + str(counts[group]))

if len(sys.argv) > 1 and sys.argv[1] == "since":
    since_text = sys.argv[2]
    print("Joined since " + since_text + ": " + str(count_joined_since(since_text)))
