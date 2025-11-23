from agents import TourismAgent
from utils import detect_intent, extract_place

def interactive_cli():
    agent = TourismAgent()
    print("Multi-Agent Tourism System (type 'exit' to quit)\n")
    while True:
        user = input("You: ").strip()
        if not user:
            continue
        if user.lower() in ('exit','quit'):
            print("Goodbye!") ; break
        place = extract_place(user)
        intents = detect_intent(user)
        if not intents:
            intents = {'weather','places'}
        result = agent.handle(user, place, intents)
        print("\nAssistant:\n" + result + "\n")

if __name__ == '__main__':
    interactive_cli()
