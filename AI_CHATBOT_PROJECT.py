print("Welcome to My AI Chatbot!")
print("Type 'bye' or 'exit' to end the conversation.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I'm doing great! Thank you for asking.")

    elif user_input == "what is your name":
        print("Bot: I am a Rule-Based AI Chatbot.")

    elif user_input == "help":
        print("Bot: I can respond to greetings and simple questions.")

    elif user_input == "thank you" or user_input == "thanks":
        print("Bot: You're welcome!")

    elif user_input == "good morning":
        print("Bot: Good morning! Have a wonderful day!")

    elif user_input == "bye" or user_input == "exit":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
