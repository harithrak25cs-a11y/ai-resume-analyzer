skills = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "machine learning",
    "data analysis",
    "communication",
    "problem solving",
    "c"
]

resume = input("Enter your resume text: ").lower()
job = input("Enter job description: ").lower()
def extract_skills(text):
    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill)

    return found_skills

resume_skills = extract_skills(resume)
job_skills = extract_skills(job)

print("Resume Skills:", resume_skills)
print("Required Skills:", job_skills)
matching_skills = []

for skill in job_skills:
    if skill in resume_skills:
        matching_skills.append(skill)

if len(job_skills) > 0:
    score = (len(matching_skills) / len(job_skills)) * 100
else:
    score = 0

print("Matching Skills:", matching_skills)
print("Resume Match Score:", round(score, 2), "%")
missing_skills = []

for skill in job_skills:
    if skill not in resume_skills:
        missing_skills.append(skill)

print("Missing Skills:", missing_skills)
print("\n===== AI RESUME ANALYSIS REPORT =====")

print("Resume Skills:", resume_skills)
print("Required Skills:", job_skills)
print("Matching Skills:", matching_skills)
print("Missing Skills:", missing_skills)
print("Match Percentage:", round(score, 2), "%")

if score >= 75:
    print("Result: Good Match")
elif score >= 40:
    print("Result: Moderate Match")
else:
    print("Result: Needs Improvement")
