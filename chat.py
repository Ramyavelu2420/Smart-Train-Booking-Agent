from gemini_client import ask_gemini

print("===== SMART TRAIN BOOKING AGENT =====")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Agent: Thank you! Goodbye.")
        break

    response = ask_gemini(user_input)

    print("\nAgent:", response)