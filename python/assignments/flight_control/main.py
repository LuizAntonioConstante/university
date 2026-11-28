import flight_system

flights = flight_system.loadData()

while True:
    keep_running = True

    print("\n--- AERIAL CONTROLLER ---\n")

    print("1 - Register Flight")
    print("2 - List Flights")
    print("3 - Buy Tickets")
    print("4 - Cancel Tickets")
    print("5 - Generate Report")
    print("6 - Exit")

    choose = input("\nChoose your option: ")

    match choose:
        case "1":
            while keep_running:
                flight = flight_system.registerFlight(flights)
                keep_running = flight_system.repeat()

        case "2":
            while keep_running:
                flight_system.listFlights(flights)
                keep_running = flight_system.repeat()

        case "3":
            while keep_running:
                flight_system.buyTicket(flights)
                keep_running = flight_system.repeat()
            
        case "4":
            while keep_running:
                flight_system.cancelTicket(flights)
                keep_running = flight_system.repeat()

        case "5":
            while keep_running:
                flight_system.generateReport(flights)
                keep_running = flight_system.repeat()

        case "6":
            print("Exiting the program...")
            break

        case _:
            print("Choose a correct option.")
