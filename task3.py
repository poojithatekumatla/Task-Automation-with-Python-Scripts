
def chatbot_response(user_input):
    """Return a response based on predefined rules."""
    user_input = user_input.lower()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi there! 👋"
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks for asking! 😊"
    elif user_input in ["what is your name", "who are you"]:
        return "I'm a simple chatbot created by you!"
    elif user_input in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day! 👋"
    else:
        return "I'm sorry, I don't understand that yet. 🤔"

def main():
    print("💬 Simple Chatbot (type 'bye' to exit)")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Bot:", response)
        if user_input.lower() in ["bye", "goodbye", "see you"]:
            break

if __name__ == "__main__":
    main()
