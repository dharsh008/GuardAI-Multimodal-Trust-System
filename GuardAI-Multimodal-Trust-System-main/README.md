# 🛡️ GuardAI: Multimodal Trust System

![GuardAI Banner](https://img.shields.io/badge/GuardAI-Multimodal%20Trust%20System-blue?style=for-the-badge&logo=shield)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Transformers](https://img.shields.io/badge/Transformers-HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Gradio](https://img.shields.io/badge/Gradio-Demo-orange?style=for-the-badge&logo=gradio&logoColor=white)

GuardAI is a deep learning-powered text analysis system designed to restore digital trust. It provides real-time verification of content authenticity, distinguishing between human-written and AI-generated text while simultaneously performing safety and intent classification.

## 🚀 Key Features

- **Real-time AI Detection**: Leverages RoBERTa-based models to detect machine-generated (LLM) text with high confidence.
- **Content Safety Assessment**: Uses zero-shot classification to categorize content (Safe, Scam, Propaganda, etc.).
- **Interactive Web UI**: A modern, sleek Gradio interface for instant analysis.
- **Deep Verdict Synthesis**: Combines linguistic signals and safety scores to provide actionable recommendations.
- **Zero-Shot Flexibility**: Adapts to various content types without requiring specific fine-tuning.

## 🛠️ Technology Stack

- **Frameworks**: [PyTorch](https://pytorch.org/), [Transformers](https://huggingface.co/docs/transformers/index)
- **Models**:
  - `roberta-base-openai-detector` for AI vs. Human classification.
  - `facebook/bart-large-mnli` for zero-shot safety categorization.
- **Frontend**: [Gradio](https://gradio.app/) for the interactive dashboard.
- **Language**: Python 3.8+

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/GuardAI.git
   cd GuardAI
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

To launch the interactive GuardAI dashboard:

```bash
python app.py
```

After running, the web interface will be available at `http://127.0.0.1:7860`.

### Workflow
1. **Input**: Paste text into the analysis box.
2. **Analysis**: Click **Shield Analysis** to trigger the twin-model pipeline.
3. **Verdict**: View the combined AI-vs-Human probability and safety labels.

## 📂 Project Structure

- `app.py`: Main Gradio application script.
- `GuardAI_Project_Report.md`: Detailed technical report and algorithm overview.
- `detector_demo.py`: Lightweight CLI demo for AI detection.
- `show_results.py`: Script to visualize or format analysis outputs.
- `requirements.txt`: Python package dependencies.

## 🛡️ Safety Categories

GuardAI classifies content into several safety-focused buckets:
- ✅ **Safe**: General, neutral content.
- 🎣 **Scam/Phishing**: Malicious intent to deceive.
- 📢 **Propaganda**: Biased or misleading information.
- 💊 **Medical Advice**: Potential health-related sensitivity.
- 💰 **Financial Tip**: Financial guidance or potential scams.

## 🔮 Future Enhancements

- **Multimodal Integration**: Support for images and audio files.
- **Browser Extension**: Real-time analysis for web browsing.
- **Custom Fine-tuning**: Improved accuracy on niche domain data.
- **API Access**: Deployment-ready endpoints for enterprise integration.

---
**GuardAI** - Restoring Trust in the Age of AI.
