from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

# Create chatbot instance
bot = ChatBot(
    "AssignmentBot",
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database_uri="sqlite:///database.sqlite3"
)

# Train chatbot with sample conversations
trainer = ListTrainer(bot)

trainer.train([
    "Good morning! How are you doing?",
    "I am doing very well, thank you for asking.",
    "You're welcome.",
    "Do you like hats?",
    "Hello",
    "Hi there!",
    "How are you?",
    "I am doing well.",
    "What is your name?",
    "My name is AssignmentBot.",
    "Bye",
    "Goodbye!"
])

# Start terminal chat session

print("Chat with the bot. Type 'quit' to exit.")

while True:
    user_input = input("user: ")

    if user_input.lower() in ["quit", "exit", "bye"]:
        print("bot: Goodbye!")
        break

    response = bot.get_response(user_input)
    print(f"bot: {response}")