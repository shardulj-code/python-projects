import re
import random
from datetime import datetime


class AdvancedChatbot:
    def __init__(self):
        self.name = "Nova"
        self.user_name = None
        self.conversation_count = 0
        self.last_topic = None
        self.mood = "friendly"

    def start(self):
        print(f"Hi! I am {self.name}, your advanced chatbot.")
        print("Type 'exit' or 'quit' to leave the chat.\n")

        while True:
            user_input = input("You: ").strip()
            if not user_input:
                print(f"{self.name}: I didn't catch that. Say something and I'll help.")
                continue

            if user_input.lower() in {"exit", "quit", "bye", "goodbye"}:
                print(f"{self.name}: Goodbye! Have a great day!")
                break

            response = self.respond(user_input)
            print(f"{self.name}: {response}")

    def respond(self, user_input):
        self.conversation_count += 1
        text = user_input.lower()

        if self.user_name is None:
            name_match = re.search(r"my name is (\w+)", text)
            if name_match:
                self.user_name = name_match.group(1).capitalize()
                return f"Nice to meet you, {self.user_name}! I'll remember that."

        if any(word in text for word in ["hello", "hi", "hey", "good morning", "good evening"]):
            return self.greeting_response()

        if any(word in text for word in ["how are you", "how do you do", "are you okay"]):
            return "I'm doing great, thanks for asking! I'm here and ready to help."

        if any(word in text for word in ["what is your name", "who are you", "your name"]):
            return f"I'm {self.name}, an advanced chatbot built in Python."

        if self.user_name and any(word in text for word in ["your name", "call me"]):
            pass

        if any(word in text for word in ["tell me a joke", "joke", "funny"]):
            return random.choice([
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "I told my computer I needed a break, and now it won't stop sending me beach wallpapers.",
                "Why did the developer go broke? Because he used up all his cache!"
            ])

        if any(word in text for word in ["time", "current time", "what time"]):
            now = datetime.now().strftime("%H:%M:%S")
            return f"The current time is {now}."

        if any(word in text for word in ["date", "today", "day"]):
            today = datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {today}."

        if any(word in text for word in ["help", "what can you do", "commands"]):
            return (
                "I can greet you, remember your name, tell jokes, share the time/date, "
                "do simple math, and chat casually."
            )

        if any(word in text for word in ["thanks", "thank you", "appreciate"]):
            return "You're welcome! I'm happy to help."

        if any(word in text for word in ["sad", "unhappy", "depressed", "bad"]):
            return "I'm sorry you feel that way. Talk to me, and I'll try to brighten your day."

        if any(word in text for word in ["happy", "great", "awesome", "good"]):
            return "That sounds wonderful! I'm glad you're feeling positive."

        if "calculate" in text or re.search(r"\d.*[+\-*/].*\d", text):
            math_result = self.simple_calculator(text)
            if math_result is not None:
                return f"The result is {math_result}."

        if any(word in text for word in ["who", "what", "why", "when", "where", "how"]):
            self.last_topic = text
            return "I can answer basic questions, but I’m still learning. Ask me about the time, date, jokes, or simple math."

        self.last_topic = text
        return (
            "I’m listening. Tell me more, or ask for help if you want to see what I can do."
        )

    def greeting_response(self):
        hour = datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"

        if self.user_name:
            return f"{greeting}, {self.user_name}! It's nice to see you again."
        return f"{greeting}! I'm {self.name}. What would you like to do today?"

    def simple_calculator(self, expression):
        cleaned = re.sub(r"[^0-9+\-*/(). ]", "", expression)
        if not cleaned or cleaned == expression and not re.search(r"\d", expression):
            return None

        try:
            result = eval(cleaned, {"__builtins__": {}}, {})
        except Exception:
            return None

        if isinstance(result, (int, float)):
            return result
        return None


if __name__ == "__main__":
    chatbot = AdvancedChatbot()
    chatbot.start()
