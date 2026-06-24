import gradio as gr
from transformers import pipeline
import torch

# Load the models (same as app.py)
print("Loading models for result demonstration...")
text_detector = pipeline("text-classification", model="roberta-base-openai-detector", framework="pt")
intent_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli", framework="pt")

def analyze_content(text):
    if not text.strip():
        return "Please enter some text to analyze.", {}, {}

    # 1. AI Detection
    detection_res = text_detector(text)[0]
    label = detection_res['label']
    score = detection_res['score']

    # Format for Gradio Label component
    detect_output = {label: score, ("Real" if label == "Fake" else "Fake"): 1 - score}

    # 2. Intent/Safety Classification
    candidate_labels = ["Safe", "Scam/Phishing", "Propaganda", "Medical Advice", "Financial Tip"]
    intent_res = intent_classifier(text, candidate_labels)
    intent_output = {label: score for label, score in zip(intent_res['labels'], intent_res['scores'])}

    # 3. Final Verdict
    verdict = f"### Final Verdict: {label.upper()}\n"
    if label == "Fake" and score > 0.8:
        verdict += "⚠️ **High Probability of AI Generation.** This text exhibits patterns commonly found in LLM outputs."
    elif label == "Real" and score > 0.8:
        verdict += "✅ **Likely Human Written.** The linguistic structure appears natural."
    else:
        verdict += "🤔 **Inconclusive.** The content has mixed signals."

    return verdict, detect_output, intent_output

# Test with sample texts
print("\n" + "="*60)
print("GUARDAI ANALYSIS RESULTS")
print("="*60)

test_texts = [
    "The socioeconomic implications of interstellar travel are vast, requiring a fundamental shift in our understanding of resource allocation.",
    "I was walking my dog today and he saw a squirrel. It was funny because he tripped over his own paws while trying to bark.",
    "URGENT: Your account has been compromised. Please click this link immediately to verify your identity and prevent permanent suspension."
]

for i, text in enumerate(test_texts, 1):
    print(f"\n--- Test Case {i} ---")
    print(f"Input Text: {text[:100]}{'...' if len(text) > 100 else ''}")

    verdict, detect_output, intent_output = analyze_content(text)

    print(f"\n{verdict}")

    print("\nAI vs Human Probability:")
    for key, value in detect_output.items():
        print(".2%")

    print("\nContent Safety Classification:")
    for key, value in intent_output.items():
        print(".2%")

    print("-" * 40)

print("\n" + "="*60)
print("Analysis Complete!")
print("For interactive analysis, visit: http://127.0.0.1:7860")
print("="*60)