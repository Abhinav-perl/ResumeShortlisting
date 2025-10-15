# mvp_resume_match.py
import docx2txt

# Step 1: Read resume text
resume_text = docx2txt.process("resume1.docx").lower()

# Step 2: Read job description
with open("job_description.txt", "r") as f:
    jd_text = f.read().lower()

# Step 3: Define a list of common skills
skills = ["python", "java", "sql", "machine learning", "flask", "excel"]

# Step 4: Match skills between resume and JD
matched_skills = [skill for skill in skills if skill in resume_text and skill in jd_text]

# Step 5: Calculate match score
match_score = (len(matched_skills) / len(skills)) * 100

# Step 6: Output results
print("Matched Skills:", matched_skills)
print("Match Score:", match_score, "%")
