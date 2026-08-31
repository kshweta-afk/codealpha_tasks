def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello" or user_input == "hi":
        return "Hi! Nice to meet you!"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "i am fine" or user_input == "i am good":
        return "That's great to hear!"

    elif user_input == "what is your name":
        return "My name is SimpleBot."

    elif user_input == "who are you":
        return "I am a basic rule-based chatbot created using Python."

    elif user_input == "what can you do":
        return "I can have a simple conversation with you."

    elif user_input == "thank you" or user_input == "thanks":
        return "You're welcome!"

    elif user_input == "good morning":
        return "Good morning! Have a wonderful day!"

    elif user_input == "good night":
        return "Good night! Sleep well!"

    elif user_input == "bye":
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


def chatbot():
    print("=" * 45)
    print("        WELCOME TO SIMPLE CHATBOT")
    print("=" * 45)
    print("You can start chatting with me.")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ")

        response = chatbot_response(user_input)

        print("Bot:", response)

        if user_input.lower() == "bye":
            break


# Start the chatbot
chatbot()
