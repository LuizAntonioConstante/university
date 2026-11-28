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

    print("\n--- REGISTER NEW FLIGHT ---\n")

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

    print("\n---LIST AVALIABLE FLIGHTS---")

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


def buyTicket(flights):

    print("\n---BUY TICKETS---")

    if len(flights) == 0:
        print("Canceled: No flights registered yet.")
        return

    flight_code = input("Enter the desired flight code: ").upper().strip()

    try:
        flight = flights[flight_code]
    except KeyError:
        print("Canceled: Flight code not found.")
        return

    if flight["seats"] <= 0:
        print("Canceled: No seats avaliable on this flight.")
        return

    name = input("Passager name: ").strip().title()
    if name == "":
            print("Canceled: Name is required.")
            return

    cpf = validateCPF()

    for p in flight["passengers"]:
        if p["cpf"] == cpf:
            print("Canceled: This CPF already has a ticket for this flight.")
            return

    passenger = {
        "name": name,
        "cpf": cpf
    }

    flight["passengers"].append(passenger.copy())
    flight["seats"] = flight["seats"] - 1

    saveData(flights)
    print(f"Ticket confirmed for {name} (CPF: {cpf}) on flight {flight_code}!")


def repeat():
    while True:
        choice = input("Do you want return to menu? (Y/N): ").strip().upper()
        if choice == "Y":
            return False

        elif choice == "N":
            return True

        else:
            print("Invalid option! Type Y or N.")

def validateCPF():
    while True:
        cpf = input("Passenger CPF (11 numbers): ").strip()
        
        if len(cpf) != 11:
            print("Error: CPF must have exactly 11 digits.")
            continue

        only_numbers = True
        for char in cpf:
            if char not in "0123456789":
                only_numbers = False
                break

        if not only_numbers:
            print("Error: CPF must contain only numbers.")
        else:
            return cpf

def cancelTicket(flights):
    print("\n--- CANCEL TICKET ---")

    if len(flights) == 0:
        print("Canceled: No flights registered yet.")
        return

    flight_code = input("Enter the flight code: ").upper().strip()

    try:
        flight = flights[flight_code]
    except KeyError:
        print("Canceled: Flight code not found.")
        return

    if len(flight["passengers"]) == 0:
        print("Canceled: There are no passengers on this flight.")
        return

    cpf = validateCPF()
    passengers_list = flight["passengers"]
    index = -1

    for i in range(len(passengers_list)):
        if passengers_list[i]["cpf"] == cpf:
            index = i
            break

    try:
        if index == -1:
            passengers_list.pop(len(passengers_list))
        removed = passengers_list.pop(index)
        flight["seats"] = flight["seats"] + 1
        saveData(flights)
        print(f"Ticket for {removed['name']} (CPF: {cpf}) canceled! 1 seat returned to flight {flight_code}.")
    except IndexError:
        print("Canceled: No reservation found for this CPF on this flight.")


def generateReport(flights):
    print("\n--- GENERATE REPORT ---")

    if len(flights) == 0:
        print("Canceled: No flights registered.")
        return

    try:
        file = open("sales_report.txt", "w", encoding="utf-8")
        file.write("FLIGHT SALES REPORT\n")
        file.write("---------------------------------\n\n")

        total = 0

        for code, info in flights.items():
            sold = len(info["passengers"])
            sub = sold * info["price"]
            total = total + sub

            file.write(f"Flight: {code} ({info['origin']} -> {info['destination']})\n")
            file.write(f"Price: ${info['price']:.2f} | Seats left: {info['seats']}\n")
            file.write(f"Sold: {sold} | Subtotal: ${sub:.2f}\n")
            file.write("Passengers:\n")

            if sold == 0:
                file.write("  None.\n")
            else:
                for p in info["passengers"]:
                    file.write(f"  - {p['name']} (CPF: {p['cpf']})\n")

            file.write("\n---------------------------------\n\n")

        file.write(f"TOTAL: ${total:.2f}\n")
        file.close()
        print("Report saved in 'sales_report.txt'!")
    except Exception as e:
        print(f"Error creating report: {e}")

