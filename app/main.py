from planner import add_event, view_events

while True:
    print("\n1. Add Event\n2. View Events\n3. Exit")
    ch = input("Choose: ")

    if ch == "1":
        event = input("Enter event: ")
        add_event(event)

    elif ch == "2":
        view_events()

    else:
        break