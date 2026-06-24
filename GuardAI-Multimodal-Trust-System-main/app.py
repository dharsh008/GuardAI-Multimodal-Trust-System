import gradio as gr
from transformers import pipeline
import torch

# Load the models
print("Loading linguistic analysis models... (this may take a moment)")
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
    # The model returns 'Real' or 'Fake'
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

# Build the UI
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🛡️ GuardAI: Multimodal Trust System")
    gr.Markdown("Detect AI-generated text and classify content safety in real-time using state-of-the-art Transformer models.")
    
    with gr.Row():
        with gr.Column():
            input_text = gr.Textbox(
                label="Content to Analyze", 
                placeholder="Paste text here...", 
                lines=10
            )
            submit_btn = gr.Button("Shield Analysis", variant="primary")
            
        with gr.Column():
            verdict_md = gr.Markdown("### Results will appear here...")
            gr.Markdown("### AI vs Human Probability")
            label_ai = gr.Label(label="Linguistic Origin")
            gr.Markdown("### Content Category / Intent")
            label_intent = gr.Label(label="Safety Classification")

    submit_btn.click(
        fn=analyze_content, 
        inputs=input_text, 
        outputs=[verdict_md, label_ai, label_intent]
    )
    
    gr.Examples(
        examples=[
            ["The socioeconomic implications of interstellar travel are vast, requiring a fundamental shift in our understanding of resource allocation."],
            ["I was walking my dog today and he saw a squirrel. It was funny because he tripped over his own paws while trying to bark."],
            ["URGENT: Your account has been compromised. Please click this link immediately to verify your identity and prevent permanent suspension."]
        ],
        inputs=input_text
    )

if __name__ == "__main__":
    demo.launch()
