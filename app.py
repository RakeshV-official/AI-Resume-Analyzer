import streamlit as st
import re

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# ===== UI Styling =====
st.markdown("""
<style>
body {
    background-color: #0f2027;
}
h1 {
    color: #00ffd5;
    text-align: center;
}
.stTextArea textarea {
    background-color: #1e2a38;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("📄 AI Resume Analyzer")

st.write("Paste your resume content below to analyze your technical profile.")

resume_text = st.text_area("Resume Text", height=300)

# ===== Skill Database =====
skills_db = {
    "Programming": ["python", "java", "c++", "javascript"],
    "Database": ["sql", "mysql", "mongodb"],
    "AI/ML": ["machine learning", "deep learning", "tensorflow", "pandas", "numpy"],
    "Cybersecurity": ["cybersecurity", "network security", "encryption", "penetration testing"],
    "Web": ["flask", "react", "html", "css"]
}

def analyze_resume(text):
    found_skills = {}
    total_skills = 0
    detected = 0

    for category, skills in skills_db.items():
        found_skills[category] = []
        for skill in skills:
            total_skills += 1
            if re.search(r"\b" + re.escape(skill) + r"\b", text.lower()):
                found_skills[category].append(skill)
                detected += 1

    score = (detected / total_skills) * 100
    return found_skills, round(score, 2)

if resume_text:

    skills_found, score = analyze_resume(resume_text)

    st.subheader("🔍 Detected Skills")

    for category, skills in skills_found.items():
        if skills:
            st.success(f"{category}: {', '.join(skills)}")

    st.subheader("📊 Resume Score")
    st.progress(int(score))
    st.write(f"Match Score: {score}%")

    st.subheader("💡 Suggestions")

    if score < 40:
        st.warning("Add more technical skills like AI/ML, Web Development or Cybersecurity.")
    elif score < 70:
        st.info("Good profile! Try adding projects and certifications.")
    else:
        st.success("Excellent Technical Resume! 🔥")

    if "project" not in resume_text.lower():
        st.warning("Add a Projects section to strengthen your resume.")

    if "intern" not in resume_text.lower():
        st.warning("Mention Internship or Experience if available.")
