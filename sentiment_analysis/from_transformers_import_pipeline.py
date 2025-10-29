from transformers import pipeline

# Load pre-trained model and tokenizer
sentiment_model = pipeline("sentiment-analysis")

def analyze_sentiment(text):
    result = sentiment_model(text)
    return result

if __name__ == "__main__":
    text = input("Enter text to analyze: ")
    sentiment = analyze_sentiment(text)
    print(f"Sentiment: {sentiment[0]['label']} with score {sentiment[0]['score']:.2f}")