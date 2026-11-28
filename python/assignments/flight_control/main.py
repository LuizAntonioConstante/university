import flight_system

flights = flight_system.loadData()

print("--- AERIAL CONTROLLER ---\n")

print("1 - Register Flight")

error = True

while error:

    choose = input("\nChoose your option: ")

    match choose:
        case "1":
            flight = flight_system.registerFlight(flights)
            error = False

        case _:
            print("Choose a correct option.")
