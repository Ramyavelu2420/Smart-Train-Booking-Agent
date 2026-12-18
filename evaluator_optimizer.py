from train_data import trains


def evaluate(train, passengers):

    if train is None:
        return None

    if train["seats"] >= passengers:
        return train

    return None


def optimize(source, destination, passengers):

    available = [
        train for train in trains
        if train["from"].lower() == source.lower()
        and train["to"].lower() == destination.lower()
        and train["seats"] >= passengers
    ]

    if not available:
        return None

    return min(available, key=lambda x: x["fare"])