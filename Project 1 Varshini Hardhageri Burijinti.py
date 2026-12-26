# DecodeBot - Improved Version with More Topics + Facts
import random
from datetime import datetime

print("=== DecodeBot ===")
print("I can chat about daily life, studies, food, weather, and also share facts!")
print("Type 'exit', 'bye' or 'quit' to stop.\n")

# Some interesting facts
facts = [
    "Honey never spoils. Archaeologists have found 3000-year-old honey that is still edible!",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries are not.",
    "A day on Venus is longer than a year on Venus.",
    "Your brain uses about 20% of your body's energy.",
    "There are more stars in the universe than grains of sand on Earth.",
    "The Eiffel Tower can be 15 cm taller during summer due to heat expansion."
]

while True:
    user_input = input("You: ").lower().strip()

    # Exit
    if user_input in ["exit", "bye", "quit", "goodbye"]:
        print("Bot: Goodbye! Keep learning and have a great day!")
        break

    # Time
    elif any(word in user_input for word in ["time", "clock"]):
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot: The current time is", current_time)

    # Date
    elif any(word in user_input for word in ["date", "today", "day"]):
        current_date = datetime.now().strftime("%A, %d %B %Y")
        print("Bot: Today is", current_date)

    # Greetings
    elif any(word in user_input for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        print("Bot:", random.choice(["Hello!", "Hi there!", "Hey! How are you doing?", "Hi! Nice to talk to you."]))

    # How are you
    elif any(word in user_input for word in ["how are you", "how r u"]):
        print("Bot:", random.choice(["I'm doing great!", "I'm fine, thanks for asking!", "All good here! How about you?"]))

    # Name
    elif any(word in user_input for word in ["your name", "who are you"]):
        print("Bot: I am DecodeBot, a rule-based chatbot made for DecodeLabs Project 1.")

    # Facts / Information
    elif any(word in user_input for word in ["fact", "facts", "tell me a fact", "interesting fact", "information"]):
        print("Bot: Here's a fact →", random.choice(facts))

    # Studies / Education
    elif any(word in user_input for word in ["study", "studies", "exam", "college", "school", "homework"]):
        print("Bot:", random.choice([
            "Studying regularly is better than studying long hours in one day!",
            "Take short breaks while studying. It helps you remember better.",
            "You can do it! Stay consistent with your studies.",
            "Focus on understanding concepts rather than just memorizing."
        ]))

    # Food
    elif any(word in user_input for word in ["food", "eat", "hungry", "breakfast", "lunch", "dinner"]):
        print("Bot:", random.choice([
            "Food is important! Don't skip meals.",
            "What's your favourite food?",
            "Eating healthy helps your brain work better too!",
            "I can't eat, but I hope you're having something delicious!"
        ]))

    # Weather talk
    elif any(word in user_input for word in ["weather", "rain", "sunny", "hot", "cold", "cloudy"]):
        print("Bot:", random.choice([
            "I can't check live weather yet, but I hope it's nice where you are!",
            "Rainy weather is perfect for studying or relaxing.",
            "Sunny days always feel good!",
            "Whatever the weather, make the most of your day!"
        ]))

    # Hobbies / Free time
    elif any(word in user_input for word in ["hobby", "hobbies", "free time", "bored"]):
        print("Bot:", random.choice([
            "What do you like to do in your free time?",
            "Hobbies are a great way to refresh your mind!",
            "You can try reading, coding, music, or sports!",
            "Being bored sometimes leads to creative ideas!"
        ]))

    # Thank you
    elif any(word in user_input for word in ["thank you", "thanks"]):
        print("Bot: You're welcome!")

    # Jokes
    elif "joke" in user_input:
        jokes = [
            "Why don’t scientists trust atoms? Because they make up everything!",
            "Why did the computer go to the doctor? It had a virus!",
            "What do you call a fake noodle? An Impasta!"
        ]
        print("Bot:", random.choice(jokes))

    # Help
    elif "help" in user_input or "what can you do" in user_input:
        print("Bot: I can chat about studies, food, weather, hobbies, tell time, date, facts and jokes!")

    # Fallback
    else:
        print("Bot:", random.choice([
            "Sorry, I didn't understand that.",
            "Can you say it differently?",
            "I'm still learning. Try asking for a fact, joke, or about studies!",
            "Interesting! Tell me more or ask something else."
        ]))
