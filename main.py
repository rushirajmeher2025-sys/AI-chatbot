import os
from dotenv import load_dotenv
from chatbot.core import get_response

# 1. Load API keys and env variables
load_dotenv()  # Loads .env file from project root

# Chat history feature
chat_history = []

# User personalization
user_profile = {
    "name": None,
    "favorite_city": None,
    "favorite_topic": None
}

def main():
    print("🤖 Hello! I'm your AI Chatbot. Type 'quit' to exit.")
    # Ask for user's name
    user_profile["name"] = input("What's your name? ")
    print(f"Welcome, {user_profile['name']}! You can set your favorite city or news topic anytime.")
    while True:
        user_input = input(f"{user_profile['name']}: ")
        if user_input.lower() == 'quit':
            print(f"Chatbot: Goodbye, {user_profile['name']}!")
            chat_history.append((user_profile['name'], user_input))
            chat_history.append(("Chatbot", f"Goodbye, {user_profile['name']}!"))
            break

        # Personalization commands
        if user_input.lower().startswith("set my city to "):
            city = user_input[15:].strip()
            user_profile["favorite_city"] = city
            print(f"Chatbot: Got it! I'll remember your favorite city is {city}.")
            chat_history.append((user_profile['name'], user_input))
            chat_history.append(("Chatbot", f"Got it! I'll remember your favorite city is {city}."))
            continue
        if user_input.lower().startswith("set my news topic to "):
            topic = user_input[21:].strip()
            user_profile["favorite_topic"] = topic
            print(f"Chatbot: Got it! I'll remember your favorite news topic is {topic}.")
            chat_history.append((user_profile['name'], user_input))
            chat_history.append(("Chatbot", f"Got it! I'll remember your favorite news topic is {topic}."))
            continue

        # Store user message
        chat_history.append((user_profile['name'], user_input))

        # Improved personalization triggers
        personalized_input = user_input
        # Handle forecast for favorite city
        if any(kw in user_input.lower() for kw in ["forecast for favorite city", "forecast for my city", "forcast for favorite city", "forcast for my city"]):
            if user_profile["favorite_city"]:
                personalized_input = user_input.lower().replace("favorite city", user_profile["favorite_city"]).replace("my city", user_profile["favorite_city"])
        # Handle direct 'favorite city' or 'my city' in weather/forecast queries
        elif user_input.lower() in ["my city", "favorite city"] and user_profile["favorite_city"]:
            personalized_input = f"weather in {user_profile['favorite_city']}"
        elif user_input.lower() in ["my news", "favorite topic"] and user_profile["favorite_topic"]:
            personalized_input = f"{user_profile['favorite_topic']} news"
        else:
            # Use favorite city/topic if user asks for "my city" or "my news" in a longer query
            if "my city" in user_input.lower() and user_profile["favorite_city"]:
                personalized_input = user_input.lower().replace("my city", user_profile["favorite_city"])
            if "favorite city" in user_input.lower() and user_profile["favorite_city"]:
                personalized_input = user_input.lower().replace("favorite city", user_profile["favorite_city"])
            if "my news" in user_input.lower() and user_profile["favorite_topic"]:
                personalized_input = user_input.lower().replace("my news", user_profile["favorite_topic"])
            if "favorite topic" in user_input.lower() and user_profile["favorite_topic"]:
                personalized_input = user_input.lower().replace("favorite topic", user_profile["favorite_topic"])

        response = get_response(personalized_input)
        print(f"Chatbot: {response}")
        # Store chatbot response
        chat_history.append(("Chatbot", response))

        # Display chat history (last 5 exchanges)
        print("\n--- Chat History (last 5 exchanges) ---")
        for speaker, msg in chat_history[-10:]:
            print(f"{speaker}: {msg}")
        print("--------------------------------------\n")

if __name__ == "__main__":
    main()
