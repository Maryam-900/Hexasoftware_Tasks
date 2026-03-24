"""
============================================================
  Sentiment Analysis System using Python
  Author  : [Your Name]
  Date    : March 2026
  Version : 1.0
============================================================

Description:
    Sentiment Analysis is the process of identifying and extracting
    subjective information from text — determining whether the expressed
    opinion is Positive, Negative, or Neutral.

    Real-world applications:
        - Analyzing customer product reviews (Amazon, Flipkart)
        - Monitoring brand reputation on social media (Twitter, Instagram)
        - Understanding user feedback in mobile apps
        - Gauging public opinion on news articles or political topics
        - Improving chatbot and virtual assistant responses

Libraries Used:
    - textblob  : Simple NLP library built on NLTK. Provides a
                  `sentiment` property that returns polarity (-1 to 1)
                  and subjectivity (0 to 1).
    - nltk      : Natural Language Toolkit — TextBlob depends on its
                  corpora for tokenization and analysis.
    - colorama  : Adds colored terminal output for better readability.
"""

# ── Imports ──────────────────────────────────────────────────────────────────
from textblob import TextBlob
from colorama import init, Fore, Style

# Initialize colorama (works on Windows, macOS, Linux)
init(autoreset=True)


# ── Helper Functions ──────────────────────────────────────────────────────────

def analyze_sentiment(text: str) -> dict:
    """
    Analyze the sentiment of the given text using TextBlob.

    TextBlob's sentiment returns two values:
        polarity    : float in [-1.0, 1.0]
                      -1.0 = very negative, 0 = neutral, 1.0 = very positive
        subjectivity: float in [0.0, 1.0]
                      0.0 = very objective, 1.0 = very subjective

    Args:
        text (str): The input text to analyze.

    Returns:
        dict: polarity, subjectivity, and sentiment label.
    """
    blob = TextBlob(text)
    polarity     = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    # Classify based on polarity score
    if polarity > 0.05:
        label = "Positive"
    elif polarity < -0.05:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "text"        : text,
        "polarity"    : round(polarity, 4),
        "subjectivity": round(subjectivity, 4),
        "sentiment"   : label,
    }


def display_result(result: dict) -> None:
    """
    Print the sentiment analysis result with color-coded output.

    Args:
        result (dict): Output from analyze_sentiment().
    """
    sentiment = result["sentiment"]

    # Choose color based on sentiment label
    if sentiment == "Positive":
        color = Fore.GREEN
        icon  = "😊"
    elif sentiment == "Negative":
        color = Fore.RED
        icon  = "😞"
    else:
        color = Fore.YELLOW
        icon  = "😐"

    print("\n" + "─" * 55)
    print(f"  Text        : {result['text']}")
    print(f"  Polarity    : {result['polarity']:+.4f}  "
          f"(range: -1.0 to +1.0)")
    print(f"  Subjectivity: {result['subjectivity']:.4f}  "
          f"(range:  0.0 to  1.0)")
    print(color + f"  Sentiment   : {sentiment} {icon}")
    print("─" * 55)


def run_demo_examples() -> None:
    """Run a set of pre-defined example sentences to showcase the system."""

    examples = [
        "I absolutely love this product! It works perfectly.",
        "This is the worst experience I have ever had.",
        "The package arrived today.",
        "The movie was okay, not great but not terrible either.",
        "Fantastic service! The staff were incredibly helpful and kind.",
        "I am very disappointed with the quality of this item.",
        "It is a book.",
        "The weather today is neither good nor bad.",
    ]

    print(Fore.CYAN + Style.BRIGHT +
          "\n  ── Demo: Pre-defined Example Sentences ──")

    for sentence in examples:
        result = analyze_sentiment(sentence)
        display_result(result)


def run_interactive_mode() -> None:
    """Allow the user to type their own text for real-time analysis."""

    print(Fore.CYAN + Style.BRIGHT +
          "\n  ── Interactive Mode (type 'quit' to exit) ──\n")

    while True:
        user_input = input("  Enter text: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print(Fore.CYAN + "\n  Exiting... Thank you for using the "
                              "Sentiment Analyzer!\n")
            break

        if not user_input:
            print(Fore.YELLOW + "  Please enter some text.\n")
            continue

        result = analyze_sentiment(user_input)
        display_result(result)
        print()


# ── Main Entry Point ──────────────────────────────────────────────────────────

def main():
    # ── Banner ────────────────────────────────────────────────────────────────
    print(Fore.CYAN + Style.BRIGHT + """
╔══════════════════════════════════════════════════════╗
║       Sentiment Analysis System using Python         ║
║       Powered by TextBlob & NLTK                     ║
╚══════════════════════════════════════════════════════╝
    """)

    print("  What would you like to do?\n")
    print("  [1] Run demo examples")
    print("  [2] Analyze your own text (interactive)")
    print("  [3] Both\n")

    choice = input("  Enter choice (1 / 2 / 3): ").strip()

    if choice == "1":
        run_demo_examples()
    elif choice == "2":
        run_interactive_mode()
    elif choice == "3":
        run_demo_examples()
        run_interactive_mode()
    else:
        print(Fore.YELLOW + "\n  Invalid choice. Running demo by default...")
        run_demo_examples()

    # ── Conclusion ────────────────────────────────────────────────────────────
    print(Fore.CYAN + """
  ── Conclusion ───────────────────────────────────────
  This project demonstrates how NLP can automatically
  detect sentiment in text using TextBlob's polarity
  scoring. It can be extended to:
    • Analyze CSV datasets of reviews
    • Integrate with Twitter/Reddit APIs
    • Build a web app using Flask or Streamlit
    • Use advanced models like BERT for higher accuracy
  ─────────────────────────────────────────────────────
    """)


if __name__ == "__main__":
    main()
