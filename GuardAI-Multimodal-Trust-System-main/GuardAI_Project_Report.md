
# 🛡️ GuardAI: Multimodal Trust System

## Project Overview
This deep learning project implements an AI-powered text analysis system for detecting AI-generated content and assessing content safety using transformer models.

## Problem Statement
With the rise of AI-generated content, distinguishing human-written from machine-generated text is increasingly difficult, enabling misinformation, academic fraud, and deceptive practices.

Existing detection tools lack real-time analysis and comprehensive safety assessment, leaving users exposed to scams, propaganda, and harmful advice.

There's an urgent need for a multimodal trust system that provides instant authenticity verification and intent classification across digital platforms.

GuardAI addresses this by leveraging deep learning transformers for real-time AI detection and content safety analysis, restoring trust in online communications.

## 10-Step Algorithm
1. System Initialization: Load pre-trained transformer models (RoBERTa for AI detection and BART for zero-shot classification) and initialize the Gradio interface.
2. Input Reception: Accept user-provided text input through the web interface or command-line interface.
3. Text Preprocessing: Clean and prepare the input text (remove extra whitespace, handle encoding) for model processing.
4. AI Detection Inference: Pass the preprocessed text through the RoBERTa-based detector model to classify as 'Real' (human) or 'Fake' (AI-generated).
5. Detection Score Extraction: Retrieve the confidence score from the detection model output, indicating the probability of AI generation.
6. Intent Classification: Apply zero-shot classification using BART model with predefined safety labels (Safe, Scam/Phishing, Propaganda, etc.).
7. Classification Score Processing: Extract and rank the classification probabilities for each safety category.
8. Verdict Synthesis: Combine detection and classification results to generate an overall assessment (e.g., "High Probability of AI Generation" if score > 0.8).
9. Result Formatting: Structure the output into user-friendly components: verdict text, probability bars, and safety labels for the interface.
10. Output Delivery: Display the complete analysis results through the Gradio web interface or print to console, including final verdict and recommendations.

## Implementation Details
- **Frontend**: Gradio web interface for real-time text analysis
- **Backend Models**:
  - RoBERTa-based AI detector (roberta-base-openai-detector)
  - BART zero-shot classifier (facebook/bart-large-mnli)
- **Technologies**: Python, Transformers, PyTorch, Gradio
- **Key Features**:
  - Real-time AI vs Human detection
  - Multi-class safety classification
  - Interactive web interface
  - Confidence scoring and visualization

## Usage Instructions
1. Install dependencies: pip install -r requirements.txt
2. Run the web app: python app.py
3. Access at http://127.0.0.1:7860
4. Paste text and click "Shield Analysis" for results

## Future Enhancements
- Integration with additional modalities (images, audio)
- Fine-tuning on custom datasets
- API development for third-party integration
- Performance optimization for production deployment

---
Generated on: March 19, 2026
GuardAI Project Report
