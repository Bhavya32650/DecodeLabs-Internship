# =========================================
# Project 1 - Rule-Based AI Chatbot
# DecodeLabs Internship Task
# =========================================

print("🤖 AI Chatbot Started!")
print("Type 'exit' to stop the chatbot.\n")

# Dictionary containing chatbot responses
responses = {

    # Greetings
    "hello": "Hi there!",
    "hi": "Hello!",
    "hey": "Hey! How can I help you?",

    # Basic conversation
    "how are you": "I am doing great!",
    "what is your name": "I am a Rule-Based AI Chatbot.",

    # Help
    "help": "You can ask me simple questions.",

    # Thanks
    "thanks": "You're welcome!",
    "thank you": "Glad to help!",

    # Bye
    "bye": "Goodbye! Have a nice day!"
}

# Infinite loop
while True:

    # Take input from user
    user_input = input("You: ")

    # Input sanitization
    clean_input = user_input.lower().strip()

    # Exit condition
    if clean_input == "exit":
        print("Bot: Chat ended successfully.")
        break

    # Get response from dictionary
    reply = responses.get(
        clean_input,
        "Bot: Sorry, I don't understand that."
    )

    # Print chatbot response
    print("Bot:", reply)