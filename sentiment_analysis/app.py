from flask import Flask, request, jsonify
from sentiment_analysis import analyze_sentiment

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get('text', '')
    sentiment = analyze_sentiment(text)
    return jsonify({'sentiment': sentiment[0]['label'], 'score': sentiment[0]['score']})

if __name__ == '__main__':
    app.run(debug=True)