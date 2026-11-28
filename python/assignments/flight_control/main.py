import flight_system

flights = flight_system.loadData()

print("--- AERIAL CONTROLLER ---\n")

print("1 - Register Flight")
print("2 - List Flights")

choose = input("\nChoose your option: ")

match choose:
    case "1":
        flight = flight_system.registerFlight(flights)

    case "2":
        flight_system.listFlights(flights)

    case "3":
        print("Choise 3")

    case "4":
        print("Choise 4")

    case "5":
        print("Choise 5")

    case "6":
        print("Choise 6")

    case _:
        print("Choose a correct option.")
