def route_request(request):

    request = request.lower()

    if "book" in request:
        return "booking"

    elif "cancel" in request:
        return "cancellation"

    elif "search" in request:
        return "search"

    else:
        return "invalid"