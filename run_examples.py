from agents import TourismAgent
from utils import detect_intent, extract_place

examples = [
    "I'm going to Bangalore, let's plan my trip.",
    "What's the temperature in Mumbai?",
    "I'm going to Goa. Give both weather and places.",
    "I'm going to Atlantis. What can I do there?"  # non-existent place should be handled
]

def run():
    agent = TourismAgent()
    for ex in examples:
        print('Input:', ex)
        place = extract_place(ex)
        intents = detect_intent(ex) or {'weather','places'}
        print('Detected place:', place, 'intents:', intents)
        out = agent.handle(ex, place, intents)
        print('Output:\n', out)
        print('-'*60)

if __name__ == '__main__':
    run()
