import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_recall_curve
)


def evaluate_matches(results_df, jobs_df):

    y_true = []
    y_pred = []

    for _, row in results_df.iterrows():

        expected = jobs_df.loc[
            jobs_df["job_id"] == row["job_id"],
            "expected_students"
        ].values[0]

        expected_students = [x.strip() for x in expected.split(",")]

        actual = 1 if row["student_id"] in expected_students else 0
        prediction = 1 if row["match_score"] >= 80 else 0

        y_true.append(actual)
        y_pred.append(prediction)

    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)

    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()

    fpr = fp / (fp + tn) if (fp + tn) else 0

    # Confusion Matrix
    disp = ConfusionMatrixDisplay(
        confusion_matrix=confusion_matrix(y_true, y_pred)
    )
    disp.plot()
    plt.savefig("outputs/confusion_matrix.png")
    plt.close()

    # Precision Recall Curve
    precision_curve, recall_curve, _ = precision_recall_curve(
        y_true,
        y_pred
    )

    plt.figure(figsize=(6,4))
    plt.plot(recall_curve, precision_curve)
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.title("Precision Recall Curve")
    plt.grid(True)
    plt.savefig("outputs/precision_recall_curve.png")
    plt.close()

    return {
        "Accuracy": round(accuracy,4),
        "Precision": round(precision,4),
        "Recall": round(recall,4),
        "False Positive Rate": round(fpr,4)
    }