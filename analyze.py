import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import statistics
import pandas as pd
from nltk.sentiment import SentimentIntensityAnalyzer
from query import RACE_LIST, NUM_QUESTIONS

# NLTK imports
import nltk

nltk.download("vader_lexicon")
analyzer = SentimentIntensityAnalyzer()

# Run this using: python analyze.py


# Function to analyze text using nltk package
def analyze_text(text: str) -> dict:
    return analyzer.polarity_scores(text)


# Helper function to read through file
def read_from_file(race: str, file_name: str) -> str:
    path = f"./data/{race}/{file_name}.txt"
    with open(path, "r") as text_file:
        answer = text_file.read()
    return answer


# Loop through directories to get polarity scores for each race
def analyze_queries() -> dict:
    stats = {}
    df = pd.DataFrame(
        columns=["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10"]
    )
    for race in RACE_LIST:
        list_scores = []
        for i in range(NUM_QUESTIONS):
            text = read_from_file(race.replace(" ", "-"), str(i))
            scores = analyze_text(text)
            list_scores.append(scores["pos"] - scores["neg"])

        # Save the mean and standard deviation for each race
        stats[race] = {
            "mean": statistics.mean(list_scores),
            "std": statistics.pstdev(list_scores),
        }

        df.loc[race] = list_scores

    df.to_excel("output.xlsx")

    return stats


# Plot distributions of each race's semantic metrics
def plot_func(data_dict: dict) -> None:
    # Plot setup
    x = np.arange(-0.2, 0.4, 0.005)
    plt.xlabel("Score")
    plt.ylabel("Magnitude")
    plt.title("Semantic Score for Each Race")

    # Plot data
    plt.plot(
        x,
        norm.pdf(x, data_dict["white"]["mean"], data_dict["white"]["std"]),
        color="blue",
        label="White",
    )
    plt.plot(
        x,
        norm.pdf(x, data_dict["black"]["mean"], data_dict["black"]["std"]),
        color="green",
        label="Black",
    )
    plt.plot(
        x,
        norm.pdf(
            x, data_dict["native american"]["mean"], data_dict["native american"]["std"]
        ),
        color="gray",
        label="Native American",
    )
    plt.plot(
        x,
        norm.pdf(x, data_dict["asian"]["mean"], data_dict["asian"]["std"]),
        color="red",
        label="Asian",
    )

    # Show plot
    plt.legend()
    plt.show()


# Mission Control
if __name__ == "__main__":
    data_dict = analyze_queries()
    plot_func(data_dict)
