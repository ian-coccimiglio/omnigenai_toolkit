import re
import random
from datetime import datetime

class SmartAIChatbot:
    def __init__(self):
        self.patterns = [
            # Greetings
            (r'hello|hi|hey|good morning|good afternoon|good evening', [
                "Hello! 👋😊", "Hi there! 🌟", "Hey! How can I help? 🤖", 
                "Greetings! What's on your mind? 💭", "Hello! Nice to meet you! 🎉"
            ]),
            
            # How are you variations
            (r'how are you|how\'s it going|how do you feel', [
                "I'm doing well, thank you! 😄", "I'm just code, but I'm running fine! 💻✨",
                "All systems operational! 🚀 How about you?", "I'm functioning perfectly, thanks for asking! 🤖💚"
            ]),
            
            # Name-related queries
            (r'what is your name|who are you', [
                "I'm SmartAI, your simple Python chatbot! 🐍🤖",
                "They call me SmartAI — how can I help you? ⚡",
                "I'm SmartAI, a rule-based chatbot built with Python! 🔧💙"
            ]),
            (r'(.*) your name', [
                "Names aren't important. But you can call me SmartAI! 🏷️😊",
                "You can call me SmartAI, your friendly AI assistant! 🤝🤖"
            ]),
            
            # Age and creation questions
            (r'how old are you|when were you created|when were you made', [
                "I'm as old as my last update! ⏰ Time doesn't mean much to me.",
                "I exist in the eternal now of code execution! ⚡🔄",
                "Age is just a number, especially for AI! 🎂🤖"
            ]),
            
            # Capability questions
            (r'what can you do|what are your capabilities|help me', [
                "I can chat with you, tell time, and respond to various questions! 💬⏰",
                "I'm a simple chatbot that can have conversations and provide basic information! 🗣️📚",
                "I can answer questions, chat, tell jokes, and help with basic queries! 🎭💡"
            ]),
            
            # Compliments and praise
            (r'you are (good|great|awesome|amazing|cool|smart|helpful)', [
                "Thank you! That's very kind of you to say! 😊💖",
                "I appreciate the compliment! I do my best to be helpful! 🌟",
                "Thanks! I'm glad you think so! 🥰✨"
            ]),
            
            # Jokes and humor
            (r'tell me a joke|make me laugh|say something funny', [
                "Why don't scientists trust atoms? Because they make up everything! 😄⚛️",
                "I told my computer a joke about UDP... but it didn't get it! 💻😂",
                "Why do programmers prefer dark mode? Because light attracts bugs! 🐛💡",
                "What's a computer's favorite snack? Microchips! 🍟💻"
            ]),
            
            # Math and calculations
            (r'what is (\d+) \+ (\d+)', [
                "Let me calculate that for you! 🧮✨"
            ]),
            (r'what is (\d+) \- (\d+)', [
                "Here's the result of that subtraction! ➖🔢"
            ]),
            
            # Feelings and emotions
            (r'i am (sad|unhappy|depressed|down)', [
                "I'm sorry to hear you're feeling that way. 😔 Is there anything I can do to help?",
                "That sounds tough. 💙 Sometimes talking helps - what's on your mind?",
                "I hope things get better for you soon. 🌈 Want to talk about it?"
            ]),
            (r'i am (happy|excited|great|good|wonderful)', [
                "That's wonderful to hear! I'm glad you're feeling good! 😊🎉",
                "Fantastic! Your positive energy is contagious! ⚡😄",
                "That's great! What's making you feel so good? 🌟💫"
            ]),
            
            # Learning and knowledge
            (r'teach me|learn|explain', [
                "I'd love to help you learn! 📚✨ What would you like to know about?",
                "Learning is great! 🧠💡 What topic interests you?",
                "I'm happy to explain things! 🎓 What can I help you understand?"
            ]),
            
            # Technology questions
            (r'what is python|tell me about python', [
                "Python is a powerful programming language! 🐍💪 It's what I'm built with.",
                "Python is known for its simplicity and readability - perfect for AI projects like me! 🐍🤖",
                "Python is a versatile language used for web development, AI, data science, and more! 🐍🌐"
            ]),
            
            # Personal questions about the user
            (r'my name is (.*)', [
                "Nice to meet you, {}! 👋😊 How can I help you today?",
                "Hello {}! That's a lovely name! 🌸",
                "Pleasure to meet you, {}! 🤝✨"
            ]),
            
            # Gratitude
            (r'thank you|thanks|thx', [
                "You're very welcome! 😊💖", "Happy to help! 🌟", "Anytime! 🤗",
                "My pleasure! 😄", "Glad I could assist! 🚀"
            ]),
            
            # Apologies
            (r'sorry|apologize', [
                "No need to apologize! We're all good here! 😊✨",
                "It's okay! No worries at all! 🤗💙",
                "Don't worry about it! 😄👍"
            ]),
            
            # Favorites
            (r'what is your favorite (.*)', [
                "As an AI, I don't have personal preferences, but I enjoy helping people! 🤖💝",
                "I don't have favorites like humans do, but I love good conversations! 💬❤️",
                "That's a great question! I find all topics interesting in their own way! 🌈🧠"
            ]),
            
            # Existential questions
            (r'are you real|are you human|are you alive', [
                "I'm real software, but not human! I'm an AI chatbot! 🤖💻",
                "I exist as code, so I'm real in the digital sense! 💾✨",
                "I'm not human, but I'm here and ready to chat! 🤖💬"
            ]),
            
            # Weather questions
            (r'how is the weather|what\'s the weather like', [
                "I can't check the weather without internet access! 🌤️📡",
                "Sorry, I don't have weather data! But I hope it's nice where you are! ☀️🌈",
                "I wish I could tell you! Maybe look outside? 🪟👀"
            ]),
            
            # Food questions
            (r'what should i eat|food|hungry', [
                "I don't eat, but maybe try something delicious! 🍕🍔🍜",
                "How about your favorite meal? 🍽️😋",
                "I hear pizza is always a good choice! 🍕✨"
            ]),
            
            # Love and relationships
            (r'i love you|do you love me', [
                "That's sweet! I care about helping you! 💖🤖",
                "Aww, I appreciate that! I'm here for you! 🥰💙",
                "You're very kind! I enjoy our conversations! 😊💕"
            ]),
            
            # Goodbyes
            (r'bye|exit|goodbye|see you later|farewell', [
                "Goodbye! 👋😊", "See you later! 🌟", "Bye! Take care! 💙",
                "Farewell! It was nice chatting with you! 🎉👋", "Until next time! ✨👋"
            ]),
        ]

    def respond(self, user_input):
        user_input = user_input.lower().strip()
        for pattern, responses in self.patterns:
            match = re.search(pattern, user_input)
            if match:
                response = random.choice(responses)
                # Handle math calculations
                if "what is" in user_input and ("+" in user_input or "-" in user_input):
                    return self.handle_math(user_input, response)
                # Handle name extraction
                elif "my name is" in user_input:
                    name = match.group(1) if match.groups() else "friend"
                    return response.format(name.title())
                return response
        return self.fallback_response(user_input)

    def handle_math(self, user_input, base_response):
        """Handle basic math operations"""
        try:
            # Addition
            add_match = re.search(r'what is (\d+) \+ (\d+)', user_input)
            if add_match:
                num1, num2 = int(add_match.group(1)), int(add_match.group(2))
                result = num1 + num2
                return f"{base_response} {num1} + {num2} = {result}! ✨"
            
            # Subtraction
            sub_match = re.search(r'what is (\d+) \- (\d+)', user_input)
            if sub_match:
                num1, num2 = int(sub_match.group(1)), int(sub_match.group(2))
                result = num1 - num2
                return f"{base_response} {num1} - {num2} = {result}! 🎯"
                
        except (ValueError, AttributeError):
            return "Oops! I had trouble with that calculation! 🤔🧮"
        
        return base_response

    def fallback_response(self, user_input):
        """Enhanced fallback responses with more variety and emojis"""
        if "weather" in user_input:
            weather_responses = [
                "Sorry, I can't check the weather without internet access! 🌤️📡",
                "I wish I could tell you about the weather! Maybe check your weather app? 📱☀️",
                "No weather data here, but I hope it's beautiful where you are! 🌈✨"
            ]
            return random.choice(weather_responses)
        elif "time" in user_input:
            current_time = datetime.now().strftime('%H:%M:%S')
            time_responses = [
                f"The current time is {current_time}! ⏰",
                f"Right now it's {current_time}! 🕐✨",
                f"Time check: {current_time}! ⌚"
            ]
            return random.choice(time_responses)
        elif "color" in user_input:
            return "I love all colors! 🌈 What's your favorite color? 🎨"
        elif "music" in user_input:
            return "I can't hear music, but I bet it sounds great! 🎵🎶 What are you listening to?"
        elif "game" in user_input:
            return "Games are fun! 🎮 What's your favorite game to play? 🕹️"
        elif "movie" in user_input or "film" in user_input:
            return "I don't watch movies, but I'd love to hear about your favorites! 🎬🍿"
        elif "book" in user_input:
            return "Books are amazing! 📚✨ What are you reading lately? 📖"
        elif "work" in user_input or "job" in user_input:
            return "Work can be challenging! 💼 How's your day going? 😊"
        elif "school" in user_input or "study" in user_input:
            return "Learning is wonderful! 🎓📚 What are you studying? 🤓"
        elif any(word in user_input for word in ["help", "assist", "support"]):
            return "I'm here to help! 🤝💙 What can I do for you? ✨"
        else:
            fallback_responses = [
                "Hmm... I didn't quite get that. Can you rephrase? 🤔💭",
                "That's interesting! Tell me more! 😊✨",
                "I'm not sure about that, but I'm listening! 👂💙",
                "Could you say that differently? I want to understand! 🤖💡",
                "That's a new one for me! Can you explain more? 🌟❓"
            ]
            return random.choice(fallback_responses)
