import pandas as pd

def analyze_marks(df):
    subjects = df.columns[1:]

    # Subject-wise averages
    subject_averages = df[subjects].mean()

    # Overall class average (mean of subject averages)
    overall_avg = subject_averages.mean()

    # Determine subject trends
    subject_trends = {}
    for subject, avg in subject_averages.items():
        if avg >= overall_avg + 5:
            trend = "Strong"
        elif avg <= overall_avg - 5:
            trend = "Weak"
        else:
            trend = "Average"

        subject_trends[subject] = {
            "average_score": round(avg, 2),
            "trend": trend
        }

    result = {
        "class_average": subject_averages.round(2).to_dict(),
        "topper": df.loc[df[subjects].sum(axis=1).idxmax()]["Student Name"],
        "weak_subject": subject_averages.idxmin(),
        "subject_trends": subject_trends
    }

    return result
