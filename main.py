from routing import route_request
from prompt_chaining import collect_details
from parallelization import parallel_search
from orchestrator_workers import orchestrator
from evaluator_optimizer import evaluate, optimize


print("================================")
print("    SMART TRAIN BOOKING AGENT")
print("================================")

request = input(
    "What do you want? (search / book / cancel): "
)

route = route_request(request)

if route == "invalid":
    print("Invalid request")

else:

    # 1. Prompt Chaining
    journey = collect_details()

    source = journey["source"]
    destination = journey["destination"]
    passengers = journey["passengers"]

    # 2. Parallelization
    available_trains, cheapest_train = parallel_search(
        source, destination, passengers
    )

    print("\nAvailable Trains:")

    for train in available_trains:
        print(train)

    # 3. Evaluator and Optimizer
    selected_train = evaluate(cheapest_train, passengers)

    if selected_train is None:

        selected_train = optimize(
            source, destination, passengers
        )

    if selected_train is None:
        print("No suitable trains available.")

    else:

        # 4. Orchestrator and Workers
        details = orchestrator(selected_train, passengers)

        print("\nRecommended Train:")
        print(selected_train["name"])

        print("\nBooking Details:")
        print("Availability:", details["availability"])
        print("Departure:", details["departure"])
        print("Arrival:", details["arrival"])
        print("Total Fare:", details["total_fare"])

        # 5. Booking confirmation
        if route == "booking":

            confirm = input(
                "\nConfirm booking? (yes/no): "
            )

            if confirm.lower() == "yes":

                selected_train["seats"] -= passengers

                print("\nBooking Successful!")
                print("Train:", selected_train["name"])
                print("Remaining seats:", selected_train["seats"])

            else:
                print("Booking cancelled.")