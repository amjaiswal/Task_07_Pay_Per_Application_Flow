import pandas as pd


def calculate_match_score(student, job):
    """
    Weighted Matching Score
    Skills      : 70%
    Experience  : 20%
    Education   : 10%
    """

    student_skills = set(
        skill.strip().lower()
        for skill in student["skills"].split(",")
    )

    job_skills = set(
        skill.strip().lower()
        for skill in job["required_skills"].split(",")
    )

    matched_skills = student_skills.intersection(job_skills)

    skill_score = (
        len(matched_skills) / len(job_skills)
    ) * 70

    experience_score = 20 if student["experience"] >= job["min_experience"] else 0

    education_score = (
        10
        if student["education"].lower() == job["education"].lower()
        else 0
    )

    total_score = round(
        skill_score + experience_score + education_score,
        2
    )

    explanation = []

    if matched_skills:
        explanation.append(
            f"Matched Skills: {', '.join(sorted(matched_skills))}"
        )

    if experience_score:
        explanation.append("Experience requirement satisfied")
    else:
        explanation.append("Experience below requirement")

    if education_score:
        explanation.append("Education matched")
    else:
        explanation.append("Education mismatch")

    return (
        total_score,
        ", ".join(sorted(matched_skills)),
        " | ".join(explanation)
    )


def match_students_jobs(students_df, jobs_df):

    results = []

    for _, student in students_df.iterrows():

        for _, job in jobs_df.iterrows():

            score, matched_skills, explanation = calculate_match_score(
                student,
                job
            )

            results.append({
                "student_id": student["student_id"],
                "student_name": student["name"],
                "job_id": job["job_id"],
                "company": job["company"],
                "role": job["role"],
                "match_score": score,
                "matched_skills": matched_skills,
                "explanation": explanation
            })

    results = pd.DataFrame(results)

    results = results.sort_values(
        by="match_score",
        ascending=False
    )

    return results