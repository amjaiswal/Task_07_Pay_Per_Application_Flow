import pandas as pd
from src.matching import match_students_jobs


def main():
    try:
        students = pd.read_csv("data/students.csv")
        jobs = pd.read_csv("data/jobs.csv")

        if students.empty:
            raise ValueError("Students dataset is empty.")

        if jobs.empty:
            raise ValueError("Jobs dataset is empty.")

        required_student_cols = [
            "student_id",
            "name",
            "skills",
            "experience",
            "education",
        ]

        required_job_cols = [
            "job_id",
            "company",
            "role",
            "required_skills",
            "min_experience",
            "education",
        ]

        for col in required_student_cols:
            if col not in students.columns:
                raise KeyError(f"Missing student column: {col}")

        for col in required_job_cols:
            if col not in jobs.columns:
                raise KeyError(f"Missing job column: {col}")

        results = match_students_jobs(students, jobs)

        student = "Amar"

        demo = results[
            results["student_name"] == student
        ].head(5)

        print("\nTop Matches for", student)
        print(
            demo[
                [
                    "company",
                    "role",
                    "match_score",
                    "explanation",
                ]
            ]
        )

    except FileNotFoundError as e:
        print("Dataset file not found.")
        print(e)

    except KeyError as e:
        print("Dataset column missing.")
        print(e)

    except ValueError as e:
        print(e)

    except Exception as e:
        print("Unexpected Error")
        print(e)


if __name__ == "__main__":
    main()