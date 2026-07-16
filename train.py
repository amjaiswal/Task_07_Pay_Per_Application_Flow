import pandas as pd
from src.model import save_model, load_model

from src.matching import match_students_jobs
from src.evaluation import evaluate_matches

students = pd.read_csv("data/students.csv")
jobs = pd.read_csv("data/jobs.csv")

results = match_students_jobs(
    students,
    jobs
)

metrics = evaluate_matches(
    results,
    jobs
)

print("\nEvaluation Metrics\n")

for key, value in metrics.items():
    print(f"{key}: {value}")

results.to_csv(
    "outputs/tuned_matches.csv",
    index=False
)

with open(
    "outputs/evaluation_metrics.txt",
    "w"
) as f:

    for key, value in metrics.items():
        f.write(f"{key}: {value}\n")

print("\nEvaluation completed.")

model = {
    "students": students,
    "jobs": jobs,
    "results": results
}

save_model(
    model,
    "models/matching_model.pkl"
)

loaded_model = load_model(
    "models/matching_model.pkl"
)

print("\nModel saved successfully.")

print(
    "Loaded records:",
    len(loaded_model["results"])
)