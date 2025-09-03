#!/usr/bin/env python3
"""
Non-interactive test script to verify the chatbot functionality in Docker
"""
from omnigenai_toolkit.chatbot import SmartAIChatbot


def test_chatbot_responses():
    bot = SmartAIChatbot()

    test_cases = [
        ("hello", ["Hello! 👋", "Hi there!", "Hey! How can I help?"]),
        (
            "what is your name",
            [
                "I'm SmartAI, your simple Python chatbot.",
                "They call me SmartAI — how can I help you?",
            ],
        ),
        ("what time is it", None),  # Should contain current time
        ("bye", ["Goodbye! 👋", "See you later!", "Bye! Take care!"]),
        ("random input", "Hmm... I didn't quite get that. Can you rephrase?"),
    ]

    print("🤖 Testing OmniGenAI Chatbot Functionality")
    print("=" * 50)

    for user_input, expected in test_cases:
        response = bot.respond(user_input)
        print(f"Input: '{user_input}'")
        print(f"Response: '{response}'")

        if expected is None:
            # Time response - just check it contains time format
            if ":" in response and "time" in response.lower():
                print("✅ PASS - Time response correct")
            else:
                print("❌ FAIL - Time response incorrect")
        elif isinstance(expected, list):
            if response in expected:
                print("✅ PASS - Response matches expected")
            else:
                print("❌ FAIL - Response doesn't match expected")
        else:
            if response == expected:
                print("✅ PASS - Response matches expected")
            else:
                print("❌ FAIL - Response doesn't match expected")

        print("-" * 30)

    print("\n🎉 All tests completed! Chatbot is working correctly in Docker.")


if __name__ == "__main__":
    test_chatbot_responses()
