import json


def loadData():
    try:
        file = open("flights.json", "r", encoding="utf-8")
        data = json.load(file)
        file.close()
        return data
    
    except FileNotFoundError:
        return {}
    except Exception:
        print("Error loading data file.")
        return {}


def saveData(flights):
    try:
        file = open("flights.json", "w", encoding="utf-8")
        json.dump(flights, file, indent=4)
        file.close()
    except Exception:
        print("Error saving data file.")


def registerFlight(flights):

    print("--- REGISTER NEW FLIGHT ---\n")

    code = input("Enter the flight code: ").strip().upper()

    if code == "":
        print("Canceled: Flight code cannot be empty.")
        return

    if code in flights:
        print("Canceled: Flight code already registered")
        return

    origin = input("Select the Origin city: ").strip().title()
    destination = input("Select the Destination city: ").strip().title()

    if origin == "" or destination == "":
        print("Canceled: The Origin and destination are required")
        return

    if origin == destination:
        print("Canceled: The Origin and Destination they cannot be the same.")
        return

    while True:
        try:
            seats = int(input("Avaliable seats: "))
            
            if seats <= 0:
                print("Error: Seats must be greater than zero")
            else:
                break
        except ValueError:
            print("Error: Enter a valid integer number.")

    while True:
        try:
            price = float(input("Ticket price: "))

            if price <= 0:
                print("Error: Price must be greater than zero")
            else:
                break
        except ValueError:
            print("Error: Enter a valid number.")

    flights[code] = {
            "origin": origin,
            "destination": destination, 
            "seats": seats,
            "price": price,
            "passengers": []
        }

    saveData(flights)
    print(f"FLight {code} registered successfully!")


def listFlights(flights):

    print("---LIST AVALIABLE FLIGHTS---")

    if len(flights) == 0:
        print("No flights registered yet.")
        return

    filter = input("Filtered by destination city? (Y/N): ").strip().upper()
    city = ""

    if filter == "Y":
        city = input("Enter the destination city: ").strip().title()

    found = False

    for code, info in flights.items():
        if filter != "Y" or info["destination"] == city:
            print(f"Code: {code}| {info['origin']} -> {info['destination']} | Price: ${info['price']:.2f} | Seats left: {info['seats']}")
            found = True

        if not found:
            print("No flights found for this destination.")
