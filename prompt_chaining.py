def get_source():
    return input("Enter source station: ").strip()

def get_destination():
    return input("Enter destination station: ").strip()

def get_passengers():
    return int(input("Enter number of passengers: "))

def collect_details():

    source = get_source()

    destination = get_destination()

    passengers = get_passengers()

    journey = {
        "source": source,
        "destination": destination,
        "passengers": passengers
    }

    return journey