def add_event(event):
    with open("../data/events.txt", "a") as f:
        f.write(event + "\n")

def view_events():
    try:
        with open("../data/events.txt", "r") as f:
            print("\nUpcoming Events:")
            print(f.read())
    except:
        print("No events found")