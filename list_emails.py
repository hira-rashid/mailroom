with open("data/subscribers.csv") as file:
    for line in file:
        parts = line.split(",")
        email = parts[2]
        if email != "email":
            print(email)
