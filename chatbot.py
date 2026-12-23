"""
CodeAlpha Python Programming Internship - Task 4: Basic Chatbot
Goal: Simple rule-based console chatbot responding to predefined user messages.
Concepts used: if-elif-else, functions, loops, input/output.
"""


def normalize_message(message):
    """Clean whitespace, lowercase text, and strip common trailing punctuation."""
    return message.strip().lower().rstrip(".!?")


def get_reply(user_message):
    """Return a predefined response based on the normalized user message."""
    text = normalize_message(user_message)

    if text in ("hello", "hi", "hey", "hii", "namaste"):
        return "Hi! Nice to meet you. How can I help you today?"
    elif text == "how are you" or text == "how are you doing":
        return "I'm fine, thanks! How are you doing?"
    elif text in ("i am fine", "i'm fine", "good", "great", "fine"):
        return "Glad to hear that! Ask me something or type 'help' to see what I can do."
    elif text in ("what is your name", "who are you", "your name"):
        return "I'm AlphaBot, a simple rule-based chatbot built in Python."
    elif text in ("who created you", "who made you"):
        return "I was created as part of the CodeAlpha Python Programming Internship!"
    elif text in ("good morning", "good afternoon", "good evening"):
        return f"{text.title()}! Hope you're having a wonderful day."
    elif text in ("help", "what can you do", "commands"):
        return (
            "You can try saying: 'hello', 'how are you', 'what is your name', "
            "'tell me a joke', 'thanks', or 'bye'."
        )
    elif text in ("tell me a joke", "joke"):
        return "Why do Python programmers prefer dark mode? Because light attracts bugs!"
    elif text in ("thanks", "thank you", "thx"):
        return "You're welcome! Happy to help."
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day ahead."
    elif not text:
        return "Please type a message so I can reply."
    else:
        return "Sorry, I didn't understand that. Type 'help' to see supported messages."


def is_exit_message(user_message):
    """Check if the user wants to end the conversation."""
    return normalize_message(user_message) in ("bye", "goodbye", "exit", "quit")


def run_chatbot():
    """Run the interactive chatbot conversation loop."""
    print("=== AlphaBot - Basic Rule-Based Chatbot ===")
    print("Type 'help' to see what I can respond to, or 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print(f"Bot: {reply}")

        if is_exit_message(user_input):
            break


if __name__ == "__main__":
    run_chatbot()
