
# Event Ticket Booking System

class Event:
    def __init__(self, event_id, name, price, seats):
        self.event_id = event_id
        self.name = name
        self.price = price
        self.seats = seats


events = [
    Event(1, "Music Concert", 500, 50),
    Event(2, "Tech Conference", 800, 30),
    Event(3, "Comedy Show", 300, 40)
]


def display_events():
    print("\nAvailable Events:")
    for event in events:
        print(
            f"{event.event_id}. {event.name} | "
            f"Price: Rs.{event.price} | "
            f"Seats: {event.seats}"
        )


def book_ticket():
    display_events()

    try:
        event_id = int(input("\nEnter Event ID: "))
        tickets = int(input("Enter Number of Tickets: "))

        for event in events:
            if event.event_id == event_id:
                if tickets <= 0:
                    print("Enter a valid ticket quantity.")
                elif tickets <= event.seats:
                    total = tickets * event.price
                    event.seats -= tickets

                    print("\nBooking Successful!")
                    print("Event:", event.name)
                    print("Tickets:", tickets)
                    print("Total Amount: Rs.", total)
                else:
                    print("Not enough seats available.")
                return

        print("Invalid Event ID.")

    except ValueError:
        print("Please enter valid numbers.")


def main():
    while True:
        print("\n===== EVENT TICKET BOOKING =====")
        print("1. View Events")
        print("2. Book Tickets")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_events()
        elif choice == "2":
            book_ticket()
        elif choice == "3":
            print("Thank you for using our system!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
