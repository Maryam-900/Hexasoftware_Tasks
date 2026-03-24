"""
One-time setup script.
Run this ONCE before using sentiment_analyzer.py to download
the NLTK corpora that TextBlob depends on.

Usage:
    python setup.py
"""

import subprocess
import sys


def install_dependencies():
    print("Installing required packages...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
    )
    print("Packages installed.\n")


def download_nltk_data():
    print("Downloading NLTK corpora required by TextBlob...")
    import nltk
    nltk.download("punkt")
    nltk.download("averaged_perceptron_tagger")
    nltk.download("brown")
    nltk.download("wordnet")
    nltk.download("omw-1.4")
    print("NLTK data downloaded.\n")


if __name__ == "__main__":
    install_dependencies()
    download_nltk_data()
    print("Setup complete. You can now run:  python sentiment_analyzer.py")
