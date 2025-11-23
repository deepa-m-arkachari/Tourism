from flask import Flask, request, jsonify
from agents import TourismAgent
from utils import extract_place, detect_intent

app = Flask(__name__)
agent = TourismAgent()

@app.route('/query', methods=['POST'])
def query():
    body = request.json or {}
    text = body.get('text','')
    if not text:
        return jsonify({'error':'please provide text in JSON body'}), 400
    place = extract_place(text)
    intents = detect_intent(text) or {'weather','places'}
    result = agent.handle(text, place, intents)
    return jsonify({'input': text, 'place': place, 'result': result})

@app.route('/health')
def health():
    return 'ok'

if __name__ == '__main__':
    app.run(debug=True, port=5000)
