from concurrent.futures import ThreadPoolExecutor
from train_data import trains


def search_available(source, destination, passengers):

    return [
        train for train in trains
        if train["from"].lower() == source.lower()
        and train["to"].lower() == destination.lower()
        and train["seats"] >= passengers
    ]


def search_cheapest(source, destination):

    matching = [
        train for train in trains
        if train["from"].lower() == source.lower()
        and train["to"].lower() == destination.lower()
    ]

    return min(matching, key=lambda x: x["fare"]) if matching else None


def parallel_search(source, destination, passengers):

    with ThreadPoolExecutor() as executor:

        available_task = executor.submit(
            search_available, source, destination, passengers
        )

        cheapest_task = executor.submit(
            search_cheapest, source, destination
        )

        return available_task.result(), cheapest_task.result()