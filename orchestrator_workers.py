def availability_worker(train, passengers):

    if train["seats"] >= passengers:
        return True

    return False


def fare_worker(train, passengers):

    return train["fare"] * passengers


def schedule_worker(train):

    return train["departure"], train["arrival"]


def orchestrator(selected_train, passengers):

    availability = availability_worker(selected_train, passengers)

    fare = fare_worker(selected_train, passengers)

    departure, arrival = schedule_worker(selected_train)

    return {
        "availability": availability,
        "total_fare": fare,
        "departure": departure,
        "arrival": arrival
    }