import datetime
import webbrowser
import pywhatkit

def chatbot():
    print("🤖 Chatbot: Hello! I can tell time, open YouTube, or search Google.")
    print("👉 Type 'time', 'youtube <query>', 'search <query>' or 'exit' to quit.\n")

    while True:
        user_input = input("You: ").lower()

        if "time" in user_input:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            print(f"🤖 Chatbot: The current time is {current_time}")

        elif user_input.startswith("youtube"):
            query = user_input.replace("youtube", "").strip()
            if query:
                print(f"🤖 Chatbot: Playing {query} on YouTube...")
                pywhatkit.playonyt(query)
            else:
                print("🤖 Chatbot: Please enter a query after 'youtube'.")

        elif user_input.startswith("search"):
            query = user_input.replace("search", "").strip()
            if query:
                print(f"🤖 Chatbot: Searching for {query} on Google...")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                print("🤖 Chatbot: Please enter a query after 'search'.")

        elif "exit" in user_input or "quit" in user_input:
            print("🤖 Chatbot: Goodbye! 👋")
            break

        else:
            print("🤖 Chatbot: Sorry, I don’t understand that.")

# Run chatbot
chatbot()
