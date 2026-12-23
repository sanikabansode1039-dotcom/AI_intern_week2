import json
from datetime import datetime

# Predefined chatbot intents and responses
intents = {
    "greeting": {
        "patterns": ["hello", "hi", "hey"],
        "response": "Hello! Welcome to our AI chatbot."
    },
    "goodbye": {
        "patterns": ["bye", "goodbye", "see you"],
        "response": "Goodbye! Have a great day."
    },
    "name": {
        "patterns": ["your name", "who are you"],
        "response": "I am an AI chatbot created using Python."
    },
    "help": {
        "patterns": ["help", "support"],
        "response": "I can answer questions about greetings, time, Python, and more."
    },
    "python": {
        "patterns": ["python", "programming"],
        "response": "Python is a popular programming language."
    },
    "ai": {
        "patterns": ["artificial intelligence", "what is ai"],
        "response": "Artificial Intelligence enables computers to perform tasks that normally require human intelligence."
    },
    "weather": {
        "patterns": ["weather"],
        "response": "I cannot check live weather in this basic version."
    },
    "thanks": {
        "patterns": ["thank you", "thanks"],
        "response": "You're welcome!"
    },
    "time": {
        "patterns": ["time", "current time"],
        "response": "The current time is " + datetime.now().strftime("%I:%M %p")
    },
    "internship": {
        "patterns": ["internship", "intern"],
        "response": "An internship provides practical experience in a professional field."
    }
}

history = []


def get_response(message):
    message = message.lower().strip()

    for intent, data in intents.items():
        for pattern in data["patterns"]:
            if pattern in message:
                return data["response"]

    return "Sorry, I didn't understand that. Could you rephrase your question?"


print("=" * 45)
print("       AI CHATBOT")
print("Type 'exit' to close the chatbot.")
print("=" * 45)

while True:
    user_input = input("\nYou: ")

    if user_input.lower().strip() == "exit":
        print("Bot: Goodbye!")
        break

    response = get_response(user_input)

    history.append({
        "user": user_input,
        "bot": response
    })

    print("Bot:", response)

with open("chat_history.json", "w", encoding="utf-8") as file:
    json.dump(history, file, indent=4)

