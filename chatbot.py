import json
import random
from utils import clean_text

class ChatBot:

    def __init__(self):
        with open("intents.json", "r") as file:
            self.data = json.load(file)

    def get_response(self, user_input):
        user_input = clean_text(user_input)

        best_match = None
        best_score = 0

        for intent in self.data["intents"]:
            for pattern in intent["patterns"]:
                pattern_clean = clean_text(pattern)

                if pattern_clean in user_input or user_input in pattern_clean:
                    score = len(pattern_clean)

                    if score > best_score:
                        best_score = score
                        best_match = intent

        if best_match:
            return random.choice(best_match["responses"])

        return "Sorry 😊 I didn’t understand that."