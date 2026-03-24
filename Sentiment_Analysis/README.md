# Sentiment Analysis System using Python

## Project Description

Sentiment Analysis (also called Opinion Mining) is a Natural Language Processing (NLP) technique used to identify and extract subjective information from text. It determines whether a piece of writing expresses a **Positive**, **Negative**, or **Neutral** opinion.

### Real-world Applications
| Industry | Use Case |
|---|---|
| E-commerce | Analyzing product reviews (Amazon, Flipkart) |
| Social Media | Monitoring brand mentions on Twitter/Instagram |
| Customer Support | Triaging feedback tickets by urgency |
| Finance | Gauging market sentiment from news headlines |
| Healthcare | Understanding patient feedback |

---

## Required Libraries

| Library | Purpose |
|---|---|
| `textblob` | Core NLP library — provides polarity & subjectivity scores |
| `nltk` | Underlying corpora and tokenizers used by TextBlob |
| `colorama` | Color-coded terminal output for better readability |

---

## Installation Steps

```bash
# Step 1 — Clone or download the project folder

# Step 2 — Install all dependencies
pip install -r requirements.txt

# Step 3 — Run the one-time setup (downloads NLTK data)
python setup.py

# Step 4 — Run the main program
python sentiment_analyzer.py
```

---

## How It Works (Code Explanation)

### 1. TextBlob Sentiment Scoring
```python
blob = TextBlob(text)
polarity     = blob.sentiment.polarity      # -1.0 to +1.0
subjectivity = blob.sentiment.subjectivity  # 0.0 to 1.0
```
TextBlob processes the text, tokenizes it, and looks up each word's sentiment weight in its built-in lexicon. The final polarity is an average across all words.

### 2. Classification Logic
```python
if polarity > 0.05:
    label = "Positive"
elif polarity < -0.05:
    label = "Negative"
else:
    label = "Neutral"
```
A small threshold (±0.05) around zero is used to avoid misclassifying mildly worded neutral sentences.

### 3. Polarity Scale
```
-1.0 ──────────── 0.0 ──────────── +1.0
Very Negative   Neutral        Very Positive
```

---

## Example Inputs and Outputs

| Input Text | Polarity | Sentiment |
|---|---|---|
| "I absolutely love this product!" | +0.625 | Positive 😊 |
| "This is the worst experience ever." | -0.800 | Negative 😞 |
| "The package arrived today." | 0.000 | Neutral 😐 |
| "Fantastic service, very helpful!" | +0.700 | Positive 😊 |
| "Very disappointed with the quality." | -0.700 | Negative 😞 |
| "It is a book." | 0.000 | Neutral 😐 |

---

## Project Structure

```
sentiment_analysis/
├── sentiment_analyzer.py   # Main program
├── setup.py                # One-time dependency & NLTK setup
├── requirements.txt        # Pinned library versions
└── README.md               # This file
```

---

## Conclusion

This project demonstrates how Python's TextBlob library can be used to build a functional sentiment analysis tool with minimal code. It classifies text as Positive, Negative, or Neutral using polarity scoring and can be extended to:

- Process CSV datasets of customer reviews
- Connect to social media APIs (Twitter, Reddit)
- Build a web interface using Flask or Streamlit
- Upgrade to transformer-based models (BERT, RoBERTa) for higher accuracy
