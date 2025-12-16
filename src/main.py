import pandas as pd
from analytics import analyze_marks
from insights_ai import generate_insight


def main():
    print("Starting marksheet analysis...")

    # Load marksheet data
    try:
        df = pd.read_csv("data/marksheet.csv")
    except FileNotFoundError:
        print("Error: marksheet.csv not found in data folder.")
        return

    # Compute analytics
    analysis = analyze_marks(df)

    print("\nComputed Analysis:")
    print(analysis)

    # Generate AI insights
    print("\nGenerating AI insights...\n")
    insight_text = generate_insight(analysis)

    print("AI Insights:")
    if insight_text:
        print(insight_text)
    else:
        print("AI insights could not be generated due to API limitations.")


if __name__ == "__main__":
    main()
