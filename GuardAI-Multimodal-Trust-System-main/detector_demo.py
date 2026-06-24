import torch
from transformers import pipeline

def run_detector_demo():
    print("🚀 Initializing GuardAI: Trending Content Detector...")
    
    # Using a simpler sentiment analysis model for demo
    try:
        detector = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    # Sample inputs
    human_text = "I went to the store today and bought some fresh apples. It was a sunny day and the cashier was very friendly."
    ai_text = "The socioeconomic implications of interstellar travel are vast, requiring a fundamental shift in our understanding of resource allocation and planetary governance."

    print("\n--- Testing Positive Sentiment Input ---")
    result_human = detector(human_text)
    print(f"Text: {human_text}")
    print(f"Result: {result_human[0]['label']} (Score: {result_human[0]['score']:.4f})\n")

    print("--- Testing Negative Sentiment Input ---")
    result_ai = detector(ai_text)
    print(f"Text: {ai_text}")
    print(f"Result: {result_ai[0]['label']} (Score: {result_ai[0]['score']:.4f})")

if __name__ == "__main__":
    run_detector_demo()
